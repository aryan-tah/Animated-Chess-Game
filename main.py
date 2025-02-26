import pygame
from config import BOARD_SIZE
from chess_game import ChessGame

pygame.init()
screen = pygame.display.set_mode((BOARD_SIZE, BOARD_SIZE))

# Load piece images
piece_images = {}
pieces = ['bP', 'bR', 'bN', 'bB', 'bQ', 'bK', 'wP', 'wR', 'wN', 'wB', 'wQ', 'wK']
for piece in pieces:
    try:
        piece_images[piece] = pygame.image.load(f'piece_images/{piece}.png')
    except pygame.error as e:
        print(f"Unable to load image: {piece}.png. Error: {e}")

if __name__ == "__main__":
    game = ChessGame(screen, piece_images)
    game.run()
