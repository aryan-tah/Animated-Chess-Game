import pygame
import chess
import unittest
from unittest.mock import patch, Mock
from chess_game import show_game_over_popup , highlight_checkmated_king
from pieces import load_pieces, draw_pieces, piece_images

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

    
if __name__ == '__main__':
    unittest.main()

