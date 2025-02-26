import pygame
import chess
from config import SQUARE_SIZE, LIGHT_BROWN, DARK_BROWN

def draw_board(screen, board, selected_square=None, last_move_square=None):
    for row in range(8):
        for col in range(8):
            rect = pygame.Rect(col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE)
            base_color = LIGHT_BROWN if (row + col) % 2 == 0 else DARK_BROWN
            pygame.draw.rect(screen, base_color, rect)