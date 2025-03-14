import pygame
import chess
import unittest
from unittest.mock import patch, Mock
from chess_game import show_game_over_popup , highlight_checkmated_king
from pieces import load_pieces, draw_pieces, piece_images
from main import store_match_history
from chess import Move
import os
import json
from menu import drawMenu, drawButton

class TestChessgame(unittest.TestCase):
    @patch('pygame.font.Font')
    @patch('pygame.display.flip')
    @patch('pygame.time.wait')

    def test_show_game_over_popup(self,mock_wait, mock_flip, mock_font):
        screen_mock = Mock()
        winner = "Black"
        font_instance = mock_font.return_value
        font_instance.render.return_value.get_rect.return_value = pygame.Rect(0,0,100,50)
        show_game_over_popup(screen_mock, winner)

        screen_mock.fill.assert_called_once_with((0,0,0))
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

        self.assertEqual(len(piece_images),12)
        mock_load.assert_called()
        mock_smoothscale.assert_called()

    @patch('pygame.image.load')
    @patch('pieces.piece_images', {'wP' : Mock(), 'bK' : Mock()})

    def test_draw_pieces(self,mock_load):
        mock_screen = Mock()
        board = chess.Board()
        board.clear_board()
        board.set_piece_at(chess.E4, chess.Piece(chess.PAWN, chess.WHITE))
        board.set_piece_at(chess.E5, chess.Piece(chess.KING, chess.WHITE))

        draw_pieces(mock_screen,board)

        self.assertTrue(mock_screen.blit.called)

class TestMenu(unittest.TestCase):
    # Test if the image loads correctly
    def test_image_loading(self):
        try:
            drawMenu()
        except Exception as e:
            self.fail(f"{type(e).__name__} thrown")

    #Test if the buttons are created
    def test_draw_button(self):
        screen = pygame.Surface((600,600))
        try:
            testButton = drawButton(screen, (200,200), "TEST")
        except Exception as e:
            self.fail("Failed to make buttons")

        self.assertIsInstance(testButton, pygame.Rect)

class TestStoreMatchHistory(unittest.TestCase):
    # For the first case we check if the match history file was created
    def test_store_match_history_file(self):
        move_stack = [Move.from_uci('e2e4'), Move.from_uci('c7c6'), Move.from_uci('g2g3')]
        winner = "Black"
        is_ai = True
        level = 2
        store_match_history(move_stack, winner, is_ai, level)

        self.assertTrue(os.path.exists("match_history.txt"))
        os.remove("match_history.txt")

    # Now we check if the moves are stored in the file correctly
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

if __name__ == '__main__':
    unittest.main()
