import pygame
import chess
from config import SQUARE_SIZE
from board import draw_board
from pieces import draw_pieces, load_pieces, piece_images
from animation import animate_move

def main():
    pygame.init()
    screen = pygame.display.set_mode((8 * SQUARE_SIZE, 8 * SQUARE_SIZE))
    clock = pygame.time.Clock()
    
    load_pieces()  # Load images for all pieces

    board = chess.Board()
    selected_square = None      # For click-to-move selection.
    last_move_square = None     # To highlight the destination of the last move.

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # On left mouse button down.
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos
                col, row = pos[0] // SQUARE_SIZE, pos[1] // SQUARE_SIZE
                square = chess.square(col, 7 - row)

                if board.piece_at(square):
                    # Select the piece to move
                    selected_square = square
                elif selected_square is not None:
                    # Attempt a move
                    target_square = square
                    move = chess.Move(selected_square, target_square)
                    if move in board.legal_moves:
                        animate_move(screen, selected_square, target_square,
                                     f"{'w' if board.piece_at(selected_square).color == chess.WHITE else 'b'}{board.piece_at(selected_square).symbol().upper()}",
                                     board.copy(), draw_board, draw_pieces)
                        board.push(move)
                        last_move_square = target_square
                    selected_square = None

        # Drawing phase
        draw_board(screen, board, selected_square, last_move_square)
        draw_pieces(screen, board)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
