import pygame
import chess
import unittest
from unittest.mock import patch, Mock,MagicMock
from chess_game import show_game_over_popup, highlight_checkmated_king
from pieces import load_pieces, draw_pieces, piece_images
from main import store_match_history
from menu import drawMenu, drawButton
from animation import animate_move
from chess import Move
import os
import json
import levels
from config import SQUARE_SIZE
from promotion import promotion_screen

class CustomTextTestResult(unittest.TextTestResult):
    def addSuccess(self, test):
        super().addSuccess(test)
        self.stream.writeln(f"{self.getDescription(test)} - PASSED ✅")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.stream.writeln(f"{self.getDescription(test)} failed - FAILED ❌")

    def addError(self, test, err):
        super().addError(test, err)
        self.stream.writeln(f"{self.getDescription(test)} failed - FAILED ❌")

# Custom test runner that uses the CustomTextTestResult.
class CustomTextTestRunner(unittest.TextTestRunner):
    resultclass = CustomTextTestResult
# --------------------------
# Tests for chess_game.py, pieces.py, main.py, and menu.py
# --------------------------

class TestChessgame(unittest.TestCase):
    @patch('pygame.font.Font')
    @patch('pygame.display.flip')
    @patch('pygame.time.wait')
    def test_show_game_over_popup(self, mock_wait, mock_flip, mock_font):
        screen_mock = Mock()
        winner = "Black"
        font_instance = mock_font.return_value
        font_instance.render.return_value.get_rect.return_value = pygame.Rect(0, 0, 100, 50)
        show_game_over_popup(screen_mock, winner)

        screen_mock.fill.assert_called_once_with((0, 0, 0))
        font_instance.render.assert_called_once_with(f"Game Over! {winner} wins!", True, (255, 0, 0))
        screen_mock.blit.assert_called()
        mock_flip.assert_called_once()
        mock_wait.assert_called_once_with(3000)

    @patch('pygame.image.load')
    @patch('pygame.transform.smoothscale')
    def test_load_pieces(self, mock_smoothscale, mock_load):
        mock_image = Mock()
        mock_load.return_value = mock_image
        mock_smoothscale.return_value = mock_image

        load_pieces()

        self.assertEqual(len(piece_images), 12)
        mock_load.assert_called()
        mock_smoothscale.assert_called()

    @patch('pygame.image.load')
    @patch('pieces.piece_images', {'wP': Mock(), 'bK': Mock()})
    def test_draw_pieces(self, mock_load):
        mock_screen = Mock()
        board = chess.Board()
        board.clear_board()
        board.set_piece_at(chess.E4, chess.Piece(chess.PAWN, chess.WHITE))
        board.set_piece_at(chess.E5, chess.Piece(chess.KING, chess.WHITE))

        draw_pieces(mock_screen, board)

        self.assertTrue(mock_screen.blit.called)

class TestMenu(unittest.TestCase):
    # Test if the buttons are created
    def test_draw_button(self):
        screen = pygame.Surface((600, 600))
        try:
            testButton = drawButton(screen, (200, 200), "TEST")
        except Exception as e:
            self.fail("Failed to make buttons")
        self.assertIsInstance(testButton, pygame.Rect)

class TestStoreMatchHistory(unittest.TestCase):
    # Check if the match history file was created
    def test_store_match_history_file(self):
        move_stack = [Move.from_uci('e2e4'), Move.from_uci('c7c6'), Move.from_uci('g2g3')]
        winner = "Black"
        is_ai = True
        level = 2
        store_match_history(move_stack, winner, is_ai, level)
        self.assertTrue(os.path.exists("match_history.txt"))
        os.remove("match_history.txt")

    # Check if the moves are stored correctly in the file
    def test_particular_match_history(self):
        move_stack = [Move.from_uci('e2e3'), Move.from_uci('c7c6'), Move.from_uci('a2a3')]
        winner = "White"
        is_ai = False
        level = 5
        store_match_history(move_stack, winner, is_ai, level)

        self.assertTrue(os.path.exists("match_history.txt"))
        with open("match_history.txt", "r") as file:
            history = json.load(file)
            test_match = history[len(history) - 1]
        self.assertEqual(test_match["winner"], winner)
        self.assertEqual(test_match["moves"], ['e2e3', 'c7c6', 'a2a3'])
        self.assertEqual(test_match["is_ai"], False)
        self.assertEqual(test_match["engine_level"], 5)
        os.remove("match_history.txt")

    # Test if multiple matches are stored
    def test_multiple_match_history(self):
        move_stack1 = [Move.from_uci('e2e4'), Move.from_uci('e7e5')]
        winner1 = "White"
        is_ai = False
        level = 5
        store_match_history(move_stack1, winner1, is_ai, level)

        move_stack2 = [Move.from_uci('c2c4'), Move.from_uci('f2f3')]
        winner2 = "White"
        is_ai = False
        level = 5
        store_match_history(move_stack2, winner2, is_ai, level)

        self.assertTrue(os.path.exists("match_history.txt"))
        with open("match_history.txt", "r") as file:
            history = json.load(file)
        self.assertTrue(len(history) == 2)

# --------------------------
# Tests for create_arrows.py
# --------------------------

class TestCreateArrows(unittest.TestCase):
    def setUp(self):
        # Create a dummy screen for drawing arrows.
        self.screen = pygame.Surface((640, 640))
        # (Assuming SQUARE_SIZE is defined in config; if necessary, you may patch it)

    def test_draw_arrow_non_knight(self):
        # Test drawing a normal arrow (non-knight move)
        with patch('pygame.draw.line') as mock_draw_line, \
             patch('pygame.draw.polygon') as mock_draw_polygon:
            from create_arrows import draw_arrow
            # Use squares that do not form a knight move (e.g. a1 to a8)
            draw_arrow(self.screen, chess.A1, chess.A8, color=(0, 255, 0, 128), width=10, flipped=False)
            self.assertTrue(mock_draw_line.called, "Expected draw_line to be called for a non-knight move.")
            self.assertTrue(mock_draw_polygon.called, "Expected draw_polygon to be called for a non-knight move.")

    def test_draw_arrow_knight(self):
        # Test drawing an arrow for a knight move (e.g. from E4 to F6)
        with patch('pygame.draw.line') as mock_draw_line, \
             patch('pygame.draw.rect') as mock_draw_rect, \
             patch('pygame.draw.polygon') as mock_draw_polygon:
            from create_arrows import draw_arrow
            draw_arrow(self.screen, chess.E4, chess.F6, color=(0, 255, 0, 128), width=10, flipped=False)
            # In the knight move branch, expect at least two lines, one rectangle, and one polygon drawn.
            self.assertTrue(mock_draw_line.call_count >= 2, "Expected at least two line draws for a knight move.")
            self.assertTrue(mock_draw_rect.called, "Expected draw_rect to be called for a knight move.")
            self.assertTrue(mock_draw_polygon.called, "Expected draw_polygon to be called for a knight move.")

    def test_draw_arrows(self):
        # Test that draw_arrows calls draw_arrow for each arrow in the list.
        from create_arrows import draw_arrows
        with patch('create_arrows.draw_arrow') as mock_draw_arrow:
            arrows = [(chess.A1, chess.A8), (chess.B1, chess.B8)]
            draw_arrows(self.screen, arrows, flipped=False)
            self.assertEqual(mock_draw_arrow.call_count, 2, "Expected draw_arrow to be called twice for two arrows.")

# --------------------------
# Tests for match_history_viewer.py
# --------------------------

class TestMatchHistoryViewer(unittest.TestCase):
    def setUp(self):
        self.screen = pygame.Surface((640, 640))
        # Ensure a clean state regarding match history file.
        if os.path.exists("match_history.txt"):
            os.remove("match_history.txt")

    def tearDown(self):
        if os.path.exists("match_history.txt"):
            os.remove("match_history.txt")

    def test_load_match_history_no_file(self):
        from match_history_viewer import load_match_history
        # Ensure file does not exist.
        if os.path.exists("match_history.txt"):
            os.remove("match_history.txt")
        history = load_match_history()
        self.assertEqual(history, [], "Expected empty history if file does not exist.")

    def test_load_match_history_with_file(self):
        from match_history_viewer import load_match_history
        test_data = [{"winner": "White", "moves": ["e2e4", "e7e5"], "is_ai": False, "engine_level": 1}]
        with open("match_history.txt", "w") as f:
            json.dump(test_data, f)
        history = load_match_history()
        self.assertEqual(history, test_data, "Loaded history does not match the test data.")

    def test_draw_button(self):
        from match_history_viewer import draw_button
        screen = self.screen
        rect = pygame.Rect(100, 100, 200, 50)
        font = pygame.font.Font(None, 36)
        # Use a mouse position that is outside the rect.
        mouse_pos = (50, 50)
        with patch('pygame.draw.rect') as mock_draw_rect:
            draw_button(screen, rect, "Test Button", font, mouse_pos)
            mock_draw_rect.assert_called(), "Expected draw_button to call pygame.draw.rect."

def test_replay_match_quit(self):
    # Test replay_match by simulating a QUIT event to exit the loop.
    from match_history_viewer import replay_match
    match = {"moves": ["e2e4", "e7e5"]}
    with patch('pygame.event.get', return_value=[pygame.event.Event(pygame.QUIT)]):
        with self.assertRaises(SystemExit):  # Expecting the function to exit
            replay_match(self.screen)
def test_match_history_menu_quit(self):
    # Test match_history_menu by simulating a QUIT event.
    from match_history_viewer import match_history_menu
    with patch('pygame.event.get', return_value=[pygame.event.Event(pygame.QUIT)]):
        with self.assertRaises(SystemExit):  # Expecting the function to exit
            match_history_menu(self.screen)


    def test_main(self):
        # Test main by patching init_game and match_history_menu.
        with patch('match_history_viewer.init_game') as mock_init_game, \
             patch('match_history_viewer.match_history_menu') as mock_menu, \
             patch('pygame.display.set_mode', return_value=self.screen):
            from match_history_viewer import main
            main()
            mock_init_game.assert_called_once(), "Expected init_game to be called in main."
            mock_menu.assert_called_once(), "Expected match_history_menu to be called in main."

# --------------------------
# Tests for board.py
# --------------------------

class TestBoard(unittest.TestCase):
    def setUp(self):
        self.screen = pygame.Surface((640, 640))
        self.board = chess.Board()

    def test_draw_board_calls_rect(self):
        from board import draw_board
        with patch('pygame.draw.rect') as mock_draw_rect:
            draw_board(self.screen, self.board)
            # There should be at least 64 calls (one for each square).
            self.assertTrue(mock_draw_rect.call_count >= 64, "Expected at least 64 calls to draw_rect for 8x8 board.")

    def test_draw_board_with_selected(self):
        from board import draw_board
        # Pass a selected square and check that a highlight color is used.
        selected_square = chess.E4
        with patch('pygame.draw.rect') as mock_draw_rect:
            draw_board(self.screen, self.board, selected_square=selected_square)
            # Import color constants from config.
            from config import HIGHLIGHT_COLOR, LIGHT_BROWN, DARK_BROWN
            found_highlight = any(call_args[0][1] == HIGHLIGHT_COLOR for call_args in mock_draw_rect.call_args_list)
            self.assertTrue(found_highlight, "Expected a square to be drawn with the HIGHLIGHT_COLOR.")

    def test_draw_board_in_checkmate(self):
        from board import draw_board
        # Simulate a checkmate situation.
        self.board.is_check = lambda: True
        self.board.is_checkmate = lambda: True
        self.board.king = lambda color: chess.E1
        self.board.turn = chess.WHITE
        with patch('pygame.draw.rect') as mock_draw_rect:
            draw_board(self.screen, self.board)
            from config import CHECKMATE_COLOR
            found_checkmate = any(call_args[0][1] == CHECKMATE_COLOR for call_args in mock_draw_rect.call_args_list)
            self.assertTrue(found_checkmate, "Expected a square to be drawn with the CHECKMATE_COLOR in checkmate.")

# --------------------------
# Tests for onevone.py
# --------------------------

class TestOneVOne(unittest.TestCase):
    @patch('onevone.run_game')
    def test_main_calls_run_game_without_ai(self, mock_run_game):
        import onevone
        onevone.main()
        mock_run_game.assert_called_once_with(is_ai=False)

# --------------------------
# Tests for stockfish.py
# --------------------------

class TestStockfish(unittest.TestCase):
    @patch('stockfish.run_game')
    def test_main_calls_run_game_with_engine(self, mock_run_game):
        import stockfish
        # Override the CHESS_ENGINE_PATH constant for testing purposes.
        stockfish.CHESS_ENGINE_PATH = "dummy_engine_path"
        stockfish.main()
        mock_run_game.assert_called_once_with(is_ai=True, engine_path="dummy_engine_path", engine_skill=2)

# --------------------------
# Tests for animate_move (animation.py)
# --------------------------

class TestAnimateMove(unittest.TestCase):

    def test_no_piece_image(self):
        """
        Test that animate_move returns immediately if no piece image is found.
        """
        # Create dummy objects for screen, board, and the drawing functions.
        dummy_screen = Mock()
        dummy_board = Mock()
        dummy_board.copy.return_value = dummy_board
        dummy_draw_board = Mock()
        dummy_draw_pieces = Mock()

        # Patch the piece_images dictionary so that it doesn't contain the key 'wP'
        with patch.dict('pieces.piece_images', {}, clear=True):
            animate_move(dummy_screen, chess.E2, chess.E4, 'wP', dummy_board, dummy_draw_board, dummy_draw_pieces)
            # Since no piece image was found, the drawing functions should not be called.
            dummy_draw_board.assert_not_called()
            dummy_draw_pieces.assert_not_called()
            self.assertFalse(dummy_screen.blit.called, "Expected screen.blit not to be called when piece image is missing.")

    def test_normal_animation(self):
        """
        Test that animate_move performs the animation loop correctly when a piece image is available.
        """
        # Patch SQUARE_SIZE and ANIMATION_SPEED for controlled behavior.
        with patch('animation.SQUARE_SIZE', 100), patch('animation.ANIMATION_SPEED', 3):
            # Create a dummy piece image with a get_rect() method.
            dummy_piece_image = Mock()
            dummy_piece_rect = pygame.Rect(0, 0, 50, 50)
            dummy_piece_image.get_rect.return_value = dummy_piece_rect

            # Patch piece_images to include the key 'wP'
            with patch.dict('pieces.piece_images', {'wP': dummy_piece_image}):
                # Create a dummy board and simulate its copy behavior.
                dummy_board = Mock()
                dummy_board_copy = Mock()
                dummy_board.copy.return_value = dummy_board_copy
                dummy_board_copy.remove_piece_at = Mock()

                # Create dummy functions for drawing the board and pieces.
                dummy_draw_board = Mock()
                dummy_draw_pieces = Mock()

                # Create a dummy screen with a blit method.
                dummy_screen = Mock()
                dummy_screen.blit = Mock()

                # Patch pygame.display.flip and pygame.time.Clock to control external behavior.
                with patch('pygame.display.flip') as mock_flip, \
                     patch('pygame.time.Clock') as mock_clock_class:
                    dummy_clock = Mock()
                    dummy_clock.tick = Mock()
                    mock_clock_class.return_value = dummy_clock

                    # Call animate_move with start_square and end_square.
                    animate_move(dummy_screen, chess.E2, chess.E4, 'wP', dummy_board, dummy_draw_board, dummy_draw_pieces)

                    # Verify that board.copy() was called and remove_piece_at was called on the copy.
                    dummy_board.copy.assert_called_once()
                    dummy_board_copy.remove_piece_at.assert_called_once_with(chess.E2)

                    # Since ANIMATION_SPEED is 3, the loop should run 3 times.
                    self.assertEqual(dummy_draw_board.call_count, 3, "draw_board should be called 3 times.")
                    self.assertEqual(dummy_draw_pieces.call_count, 3, "draw_pieces should be called 3 times.")
                    self.assertEqual(dummy_screen.blit.call_count, 3, "screen.blit should be called 3 times.")
                    self.assertEqual(mock_flip.call_count, 3, "pygame.display.flip should be called 3 times.")
                    self.assertEqual(dummy_clock.tick.call_count, 3, "Clock.tick should be called 3 times.")
                    # Check that tick is always called with the argument 60.
                    for call in dummy_clock.tick.call_args_list:
                        self.assertEqual(call[0][0], 60, "Clock.tick should be called with 60.")
# --------------------------
# Tests for levels (levels.py)
# --------------------------
class TestLevelsFunctions(unittest.TestCase):
    @patch('pygame.display.set_mode')
    def test_ensure_display_returns_surface(self, mock_set_mode):
        # Return an actual pygame.Surface so that drawing functions work
        dummy_surface = pygame.Surface((11 * SQUARE_SIZE, 8 * SQUARE_SIZE))
        mock_set_mode.return_value = dummy_surface
        
        result = levels.ensure_display()
        self.assertIs(result, dummy_surface)
        self.assertEqual(result.get_size(), (11 * SQUARE_SIZE, 8 * SQUARE_SIZE))

    @patch('levels.run_game')
    def test_start_level_1(self, mock_run_game):
        levels.start_level(1)
        mock_run_game.assert_called_once_with(is_ai=True, engine_skill=1)

    @patch('levels.run_game')
    def test_start_level_2(self, mock_run_game):
        levels.start_level(2)
        mock_run_game.assert_called_once_with(is_ai=True, engine_skill=2)

    @patch('levels.run_game')
    def test_start_level_3(self, mock_run_game):
        levels.start_level(3)
        mock_run_game.assert_called_once_with(is_ai=True, engine_skill=3)
# --------------------------
# Tests for promotion (promotion.py)
# --------------------------

class TestPromotionScreen(unittest.TestCase):
    def setUp(self):
        pygame.init()
        # Create an off-screen surface to simulate the screen (no actual window opens)
        self.screen = pygame.Surface((500, 300))
    
    def tearDown(self):
        pygame.quit()

    def get_click_event(self, option_index):
        """
        Calculate the simulated mouse click event position for a given promotion option index.
        The promotion_screen function displays options ["Q", "R", "B", "N"].
        """
        # The calculations inside promotion_screen:
        #   total_width = len(options)*100 - 20, where len(options)==4 --> total_width = 400 - 20 = 380.
        #   start_x = (screen_width - total_width) // 2 = (500 - 380)//2 = 60
        #   y = screen_height // 2 = 150
        start_x = 60
        y = 150
        # For each option, its x coordinate starts at: start_x + i * 100 and has width 80.
        # We'll click at 10 pixels inside the rect: (start_x + option_index*100 + 10, y + 10)
        click_x = start_x + option_index * 100 + 10
        click_y = y + 10
        return pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(click_x, click_y))

    @patch('pygame.font.Font')
    @patch('pygame.image.load')
    @patch('pygame.transform.scale')
    @patch('pygame.display.flip')
    @patch('pygame.event.get')
    def test_promotion_screen_white_returns_each_piece(self, mock_event_get, mock_flip, mock_transform_scale, mock_image_load, mock_font):
        # Setup dummy surface for images and font rendering
        dummy_piece_surface = pygame.Surface((80, 80))
        mock_image_load.return_value = dummy_piece_surface
        mock_transform_scale.return_value = dummy_piece_surface
        
        # Create a dummy font that returns a surface when render is called
        dummy_font = MagicMock()
        dummy_font.render.return_value = pygame.Surface((200, 50))
        mock_font.return_value = dummy_font

        # Promotion options mapping in the function: ["Q", "R", "B", "N"]
        promotion_mapping = {
            0: chess.QUEEN,
            1: chess.ROOK,
            2: chess.BISHOP,
            3: chess.KNIGHT
        }

        for index, expected_piece in promotion_mapping.items():
            # Set up the fake event for this piece option.
            fake_event = self.get_click_event(index)
            # The function loops until a valid click, so we supply the event then an empty list.
            mock_event_get.side_effect = [[fake_event], []]

            # Test with white pieces
            selected_piece = promotion_screen(self.screen, chess.WHITE)
            self.assertEqual(selected_piece, expected_piece, f"Failed for white option index {index}")

    @patch('pygame.font.Font')
    @patch('pygame.image.load')
    @patch('pygame.transform.scale')
    @patch('pygame.display.flip')
    @patch('pygame.event.get')
    def test_promotion_screen_black_returns_each_piece(self, mock_event_get, mock_flip, mock_transform_scale, mock_image_load, mock_font):
        # Setup dummy surface for images and font rendering
        dummy_piece_surface = pygame.Surface((80, 80))
        mock_image_load.return_value = dummy_piece_surface
        mock_transform_scale.return_value = dummy_piece_surface

        # Create a dummy font that returns a surface when render is called
        dummy_font = MagicMock()
        dummy_font.render.return_value = pygame.Surface((200, 50))
        mock_font.return_value = dummy_font

        promotion_mapping = {
            0: chess.QUEEN,
            1: chess.ROOK,
            2: chess.BISHOP,
            3: chess.KNIGHT
        }

        for index, expected_piece in promotion_mapping.items():
            fake_event = self.get_click_event(index)
            mock_event_get.side_effect = [[fake_event], []]

            selected_piece = promotion_screen(self.screen, chess.BLACK)
            self.assertEqual(selected_piece, expected_piece, f"Failed for black option index {index}")
            
if __name__ == '__main__':
 	       unittest.main(testRunner=CustomTextTestRunner(verbosity=2))
     
