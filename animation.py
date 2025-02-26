import pygame
from config import SQUARE_SIZE, ANIMATION_SPEED
from pieces import piece_images

def animate_move(screen, start_square, end_square, piece_key, board, draw_board, draw_pieces):
    import chess

    start_col, start_row = chess.square_file(start_square), 7 - chess.square_rank(start_square)
    end_col, end_row = chess.square_file(end_square), 7 - chess.square_rank(end_square)

    start_x = start_col * SQUARE_SIZE + SQUARE_SIZE // 2
    start_y = start_row * SQUARE_SIZE + SQUARE_SIZE // 2
    end_x = end_col * SQUARE_SIZE + SQUARE_SIZE // 2
    end_y = end_row * SQUARE_SIZE + SQUARE_SIZE // 2

    piece_image = piece_images.get(piece_key)
    if not piece_image:
        return

    piece_rect = piece_image.get_rect()
    temp_board = board.copy()
    temp_board.remove_piece_at(start_square)

    clock = pygame.time.Clock()
    for i in range(1, ANIMATION_SPEED + 1):
        alpha = i / ANIMATION_SPEED
        x = (1 - alpha) * start_x + alpha * end_x - piece_rect.width // 2
        y = (1 - alpha) * start_y + alpha * end_y - piece_rect.height // 2

        draw_board(screen, temp_board)
        draw_pieces(screen, temp_board)
        screen.blit(piece_image, (x, y))
        pygame.display.flip()
        clock.tick(60)  # Maintain consistent animation speed
