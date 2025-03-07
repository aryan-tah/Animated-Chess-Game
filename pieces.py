import pygame
import chess
from config import SQUARE_SIZE


piece_images = {}

def load_pieces():
    global piece_images
    pieces = ['bP', 'bR', 'bN', 'bB', 'bQ', 'bK', 'wP', 'wR', 'wN', 'wB', 'wQ', 'wK']
    for piece in pieces:
        try:
            image = pygame.image.load(f'assets/piece_images/{piece}.png')
            piece_images[piece] = pygame.transform.smoothscale(image, (SQUARE_SIZE - 10, SQUARE_SIZE - 10))
        except pygame.error:
            print(f"Warning: Could not load image {piece}.png")

def draw_pieces(screen, board, flipped=False):
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece:
            piece_key = f"{'w' if piece.color == chess.WHITE else 'b'}{piece.symbol().upper()}"
            if piece_key in piece_images:
                col, row = chess.square_file(square), chess.square_rank(square)
                if flipped:
                    col, row = 7 - col, 7 - row
                piece_image = piece_images[piece_key]
                piece_rect = piece_image.get_rect(center=(col * SQUARE_SIZE + SQUARE_SIZE // 2, (7 - row) * SQUARE_SIZE + SQUARE_SIZE // 2))
                screen.blit(piece_image, piece_rect)

