import pygame
import chess
import unittest
from unittest.mock import patch, Mock
from chess_game import show_game_over_popup , highlight_checkmated_king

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
    
if __name__ == '__main__':
    unittest.main()

