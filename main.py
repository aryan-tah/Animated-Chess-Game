import pygame
import chess
from config import SQUARE_SIZE
from board import draw_board

def main():
    pygame.init()
    screen = pygame.display.set_mode((8 * SQUARE_SIZE, 8 * SQUARE_SIZE))
    board = chess.Board()
    draw_board(screen, board)
    pygame.display.flip()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()

if __name__ == "__main__":
    main()