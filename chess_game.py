import pygame
import chess
from config import SQUARE_SIZE
from board import draw_board, draw_pieces

class ChessGame:
    def __init__(self, screen, piece_images):
        self.screen = screen
        self.piece_images = piece_images
        self.board = chess.Board()
        self.selected_square = None
        self.running = True

    def handle_click(self, pos):
        x, y = pos
        col = x // SQUARE_SIZE
        row = y // SQUARE_SIZE
        square = chess.square(col, 7 - row)

        if self.selected_square is None:
            if self.board.piece_at(square):  # Select only if there's a piece
                self.selected_square = square
        else:
            move = chess.Move(self.selected_square, square)
            if move in self.board.legal_moves:
                self.board.push(move)
            self.selected_square = None

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_click(event.pos)

            draw_board(self.screen)
            draw_pieces(self.screen, self.board, self.piece_images)
            pygame.display.flip()

        pygame.quit()
