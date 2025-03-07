import pygame
import chess
from config import SQUARE_SIZE, LIGHT_BROWN, DARK_BROWN, HIGHLIGHT_COLOR, CHECKMATE_COLOR

def draw_board(screen, board, selected_square=None, last_move_square=None, flipped=False):
    for row in range(8):
        for col in range(8):
            square = chess.square(col, 7 - row if not flipped else row)
            rect = pygame.Rect(col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE)
            base_color = LIGHT_BROWN if (row + col) % 2 == 0 else DARK_BROWN
            if square == selected_square or square == last_move_square:
                color = HIGHLIGHT_COLOR
            else:
                color = base_color
            
            pygame.draw.rect(screen, color, rect)
            if board.is_check():
                king_square = board.king(chess.WHITE) if board.turn == chess.WHITE else board.king(chess.BLACK)
                if square == king_square and square != selected_square and square != last_move_square:
                    overlay = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE))
                    overlay.set_alpha(100)
                    overlay.fill((255, 100, 100))
                    screen.blit(overlay, rect.topleft)
            if board.is_checkmate():
                if square == king_square:
                    pygame.draw.rect(screen, CHECKMATE_COLOR, rect)

