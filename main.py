import pygame
import chess
from config import SQUARE_SIZE
from board import draw_board
from pieces import draw_pieces, load_pieces, piece_images
from animation import animate_move
from ChessEngine import ChessEngine  # Import ChessEngine
def main():
    pygame.init()
    screen = pygame.display.set_mode((8 * SQUARE_SIZE, 8 * SQUARE_SIZE))
    clock = pygame.time.Clock()

    load_pieces()  # Load images for all pieces
    # Initialize Stockfish engine
    engine = ChessEngine("C:\\Users\\tanis\\Downloads\\CS\\CS -100\\cs-100 final project\\stockfish-windows-x86-64-avx2\\stockfish\\stockfish-windows-x86-64-avx2.exe")
    engine.set_skill_level(2)  # Set the engine's skill level (0-20)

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
                drag_start_pos = event.pos
                col, row = event.pos[0] // SQUARE_SIZE, event.pos[1] // SQUARE_SIZE
                square = chess.square(col, 7 - row)
                piece = board.piece_at(square)
                # Only allow dragging if it's your piece.
                if piece and piece.color == board.turn:
                    dragging = True
                    dragging_from_square = square
                    dragging_piece = piece
                    dragging_piece_key = f"{'w' if piece.color == chess.WHITE else 'b'}{piece.symbol().upper()}"
                    # Calculate offset so the piece doesn't jump.
                    square_top_left = (col * SQUARE_SIZE, row * SQUARE_SIZE)
                    dragging_offset_x = event.pos[0] - square_top_left[0]
                    dragging_offset_y = event.pos[1] - square_top_left[1]
                # If you click on an enemy piece without a selection, do nothing.
                # (Enemy captures are handled via click-to-move when you already have a selected piece.)

            # On left mouse button up.
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                drag_end_pos = event.pos
                if drag_start_pos:
                    dx = drag_end_pos[0] - drag_start_pos[0]
                    dy = drag_end_pos[1] - drag_start_pos[1]
                    dist = (dx**2 + dy**2)**0.5
                else:
                    dist = 0
                col, row = event.pos[0] // SQUARE_SIZE, event.pos[1] // SQUARE_SIZE
                target_square = chess.square(col, 7 - row)

                if dist < DRAG_THRESHOLD:
                    # Handle as a click.
                    if dragging:
                        # If you clicked on the same square where you began dragging,
                        # simply select that piece.
                        if target_square == dragging_from_square:
                            selected_square = dragging_from_square
                        else:
                            # If the mouse was released on a different square,
                            # attempt a move from the original square.
                            move = chess.Move(dragging_from_square, target_square)
                            if move in board.legal_moves:
                                animate_move(screen, dragging_from_square, target_square,
                                             f"{'w' if board.piece_at(dragging_from_square).color == chess.WHITE else 'b'}{board.piece_at(dragging_from_square).symbol().upper()}",
                                             board.copy(), draw_board, draw_pieces)
                                board.push(move)
                                last_move_square = target_square
                                # Make Stockfish move for black
                                if board.turn == chess.BLACK:
                                    best_move = engine.get_best_move(board)
                                
                                    animate_move(screen, best_move.from_square, best_move.to_square,
                                                 f"{'w' if board.piece_at(best_move.from_square).color == chess.WHITE else 'b'}{board.piece_at(best_move.from_square).symbol().upper()}",
                                                 board.copy(), draw_board, draw_pieces)
                                    board.push(best_move)
                                    last_move_square = best_move.to_square
                            # Clear any selection after a move.
                            selected_square = None
                    else:
                        # No dragging – a click using the already selected piece.
                        if selected_square is not None:
                            move = chess.Move(selected_square, target_square)
                            if move in board.legal_moves:
                                animate_move(screen, selected_square, target_square,
                                             f"{'w' if board.piece_at(selected_square).color == chess.WHITE else 'b'}{board.piece_at(selected_square).symbol().upper()}",
                                             board.copy(), draw_board, draw_pieces)
                                board.push(move)
                                last_move_square = target_square
                                # Make Stockfish move for black
                                if board.turn == chess.BLACK:
                                    best_move = engine.get_best_move(board)
                                    animate_move(screen, best_move.from_square, best_move.to_square,
                                                 f"{'w' if board.piece_at(best_move.from_square).color == chess.WHITE else 'b'}{board.piece_at(best_move.from_square).symbol().upper()}",
                                                 board.copy(), draw_board, draw_pieces)
                                    board.push(best_move)
                                    last_move_square = best_move.to_square
                            selected_square = None
                        else:
                            # If nothing is selected and you click on a friendly piece,
                            # select it.
                            piece = board.piece_at(target_square)
                            if piece and piece.color == board.turn:
                                selected_square = target_square
                else:
                    # Process as a drag move.
                    if dragging:
                        move = chess.Move(dragging_from_square, target_square)
                        if move in board.legal_moves:
                            board.push(move)
                            last_move_square = target_square
                            # Make Stockfish move for black
                            if board.turn == chess.BLACK:
                                best_move = engine.get_best_move(board)
                                animate_move(screen, best_move.from_square, best_move.to_square,
                                             f"{'w' if board.piece_at(best_move.from_square).color == chess.WHITE else 'b'}{board.piece_at(best_move.from_square).symbol().upper()}",
                                             board.copy(), draw_board, draw_pieces)
                                board.push(best_move)
                                last_move_square = best_move.to_square
                    # Clear drag-related variables.
                dragging = False
                dragging_piece = None
                dragging_piece_key = None
                dragging_from_square = None
                drag_start_pos = None

        # Drawing phase:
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
        if board.is_checkmate():
            from chess_game import highlight_checkmated_king, show_game_over_popup
            highlight_checkmated_king(screen, board)
            pygame.display.flip()
            pygame.time.wait(2000)  # Wait 2 seconds to show the checkmate symbol.
            winner = "White" if board.turn == chess.BLACK else "Black"
            show_game_over_popup(screen, winner)
            running = False

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()