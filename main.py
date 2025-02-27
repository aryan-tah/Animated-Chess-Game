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
    dragging = False            # True when dragging a piece.
    drag_start_pos = None       # Records initial mouse down position.
    dragging_piece = None
    dragging_piece_key = None
    dragging_from_square = None
    dragging_offset_x = 0
    dragging_offset_y = 0

    DRAG_THRESHOLD = 10  # Pixels to distinguish a click from a drag.

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # On left mouse button down.
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos
                drag_start_pos = pos
                col, row = pos[0] // SQUARE_SIZE, pos[1] // SQUARE_SIZE
                square = chess.square(col, 7 - row)
                if board.piece_at(square):
                    # Begin dragging the piece.
                    dragging = True
                    dragging_from_square = square
                    dragging_piece = board.piece_at(square)
                    dragging_piece_key = f"{'w' if dragging_piece.color == chess.WHITE else 'b'}{dragging_piece.symbol().upper()}"
                    # Clear any previous click selection.
                    selected_square = None
                    # Calculate the offset so the piece doesn't jump.
                    square_top_left = (col * SQUARE_SIZE, row * SQUARE_SIZE)
                    dragging_offset_x = pos[0] - square_top_left[0]
                    dragging_offset_y = pos[1] - square_top_left[1]
                else:
                    # If no piece is at the clicked square and a piece was selected,
                    # attempt a click-to-move.
                    if selected_square is not None:
                        target_square = square
                        move = chess.Move(selected_square, target_square)
                        if move in board.legal_moves:
                            # Animate click-to-move.
                            animate_move(screen, selected_square, target_square,
                                         f"{'w' if board.piece_at(selected_square).color == chess.WHITE else 'b'}{board.piece_at(selected_square).symbol().upper()}",
                                         board.copy(), draw_board, draw_pieces)
                            board.push(move)
                            last_move_square = target_square
                        selected_square = None

            # On left mouse button up.
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                if dragging:
                    drag_end_pos = event.pos
                    dx = drag_end_pos[0] - drag_start_pos[0]
                    dy = drag_end_pos[1] - drag_start_pos[1]
                    dist = (dx**2 + dy**2)**0.5
                    col, row = drag_end_pos[0] // SQUARE_SIZE, drag_end_pos[1] // SQUARE_SIZE
                    target_square = chess.square(col, 7 - row)
                    
                    if dist < DRAG_THRESHOLD:
                        # Treat as a click-to-move.
                        if selected_square is None:
                            if board.piece_at(target_square):
                                selected_square = target_square
                        else:
                            move = chess.Move(selected_square, target_square)
                            if move in board.legal_moves:
                                animate_move(screen, selected_square, target_square,
                                             f"{'w' if board.piece_at(selected_square).color == chess.WHITE else 'b'}{board.piece_at(selected_square).symbol().upper()}",
                                             board.copy(), draw_board, draw_pieces)
                                board.push(move)
                                last_move_square = target_square
                            selected_square = None
                    else:
                        # Process as drag-and-drop move (no animation).
                        move = chess.Move(dragging_from_square, target_square)
                        if move in board.legal_moves:
                            board.push(move)
                            last_move_square = target_square
                    # Reset drag variables.
                    dragging = False
                    dragging_piece = None
                    dragging_piece_key = None
                    dragging_from_square = None
                    drag_start_pos = None

        # Drawing phase:
        # Draw board with highlights for selected and last move squares.
        draw_board(screen, board, selected_square, last_move_square)
        
        # When dragging, draw all pieces except the one being dragged.
        if dragging and dragging_from_square is not None:
            temp_board = board.copy()
            temp_board.remove_piece_at(dragging_from_square)
            draw_pieces(screen, temp_board)
        else:
            draw_pieces(screen, board)
        
        # If dragging, draw the piece following the mouse cursor.
        if dragging and dragging_piece and dragging_piece_key:
            mx, my = pygame.mouse.get_pos()
            piece_img = piece_images.get(dragging_piece_key)
            if piece_img:
                pos_x = mx - dragging_offset_x
                pos_y = my - dragging_offset_y
                screen.blit(piece_img, (pos_x, pos_y))
        

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
