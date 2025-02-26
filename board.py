import pygame
import chess
from config import SQUARE_SIZE, LIGHT_BROWN, DARK_BROWN

def draw_board(screen):
    """Draws the chessboard."""
    for row in range(8):
        for col in range(8):
            color = LIGHT_BROWN if (row + col) % 2 == 0 else DARK_BROWN
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_pieces(screen, board, piece_images):
    for row in range(8):
        for col in range(8):
            square = chess.square(col, 7 - row)  # Correct square indexing
            piece = board.piece_at(square)
            if piece:
                piece_key = f"{'w' if piece.color == chess.WHITE else 'b'}{piece.symbol().upper()}"
                if piece_key in piece_images:
                    piece_image = piece_images[piece_key]
                    piece_rect = piece_image.get_rect()

                    # Center the piece inside the square
                    piece_rect.center = (
                        col * SQUARE_SIZE + SQUARE_SIZE // 2,
                        row * SQUARE_SIZE + SQUARE_SIZE // 2
                    )

                    screen.blit(piece_image, piece_rect)
