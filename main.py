import pygame
import chess
from config import SQUARE_SIZE
from board import draw_board
from pieces import draw_pieces, load_pieces, piece_images
from animation import animate_move

def get_board_square(pos, flipped):
    """
    Convert a mouse position (x, y) to a chess square.
    If flipped is True, the coordinates are inverted accordingly.
    """
    mouse_x, mouse_y = pos
    # Calculate column and row based on the SQUARE_SIZE
    col = mouse_x // SQUARE_SIZE
    row = mouse_y // SQUARE_SIZE
    if flipped:
        col = 7 - col
        row = 7 - row
    # chess.square expects file (col) and rank; note that the rank is inverted
    return chess.square(col, 7 - row)

def run_game(is_ai=False, engine_path=None, engine_skill=2):
    pygame.init()
    screen = pygame.display.set_mode((8 * SQUARE_SIZE, 8 * SQUARE_SIZE))
    clock = pygame.time.Clock()
    load_pieces()  

    if is_ai:
        from ChessEngine import ChessEngine
        engine = ChessEngine(engine_path)
        engine.set_skill_level(engine_skill)

    board = chess.Board()
    selected_square = None
    last_move_square = None
    dragging = False
    drag_start_pos = None
    dragging_piece = None
    dragging_piece_key = None
    dragging_from_square = None
    dragging_offset_x = 0
    dragging_offset_y = 0
    flipped = False  # Tracks board orientation in 1v1 mode

    DRAG_THRESHOLD = 10

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                drag_start_pos = event.pos
                # Use the helper function to get the square based on the current orientation
                square = get_board_square(event.pos, flipped if not is_ai else False)
                piece = board.piece_at(square)
                if piece and piece.color == board.turn:
                    dragging = True
                    dragging_from_square = square
                    dragging_piece = piece
                    dragging_piece_key = f"{'w' if piece.color == chess.WHITE else 'b'}{piece.symbol().upper()}"
                    # Calculate the top-left of the square in screen coordinates.
                    # When flipped, we still need the original screen coordinates for dragging visuals.
                    col = event.pos[0] // SQUARE_SIZE
                    row = event.pos[1] // SQUARE_SIZE
                    square_top_left = (col * SQUARE_SIZE, row * SQUARE_SIZE)
                    dragging_offset_x = event.pos[0] - square_top_left[0]
                    dragging_offset_y = event.pos[1] - square_top_left[1]

            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                drag_end_pos = event.pos
                if drag_start_pos:
                    dx = drag_end_pos[0] - drag_start_pos[0]
                    dy = drag_end_pos[1] - drag_start_pos[1]
                    dist = (dx**2 + dy**2)**0.5
                else:
                    dist = 0

                # Get the target square using the same helper function
                target_square = get_board_square(event.pos, flipped if not is_ai else False)

                if dist < DRAG_THRESHOLD:
                    if dragging:
                        if target_square == dragging_from_square:
                            selected_square = dragging_from_square
                        else:
                            move = chess.Move(dragging_from_square, target_square)
                            if move in board.legal_moves:
                                animate_move(screen, dragging_from_square, target_square,
                                             dragging_piece_key, board.copy(), draw_board, draw_pieces)
                                board.push(move)
                                last_move_square = target_square
                                if not is_ai:
                                    flipped = not flipped  # Flip board after each move in 1v1 mode
                        selected_square = None
                    else:
                        if selected_square is not None:
                            move = chess.Move(selected_square, target_square)
                            if move in board.legal_moves:
                                piece_key = f"{'w' if board.piece_at(selected_square).color == chess.WHITE else 'b'}{board.piece_at(selected_square).symbol().upper()}"
                                animate_move(screen, selected_square, target_square,
                                             piece_key, board.copy(), draw_board, draw_pieces)
                                board.push(move)
                                last_move_square = target_square
                                if not is_ai:
                                    flipped = not flipped  # Flip board after each move in 1v1 mode
                            selected_square = None
                        else:
                            piece = board.piece_at(target_square)
                            if piece and piece.color == board.turn:
                                selected_square = target_square
                else:
                    if dragging:
                        move = chess.Move(dragging_from_square, target_square)
                        if move in board.legal_moves:
                            board.push(move)
                            last_move_square = target_square
                            if not is_ai:
                                flipped = not flipped  # Flip board after each move in 1v1 mode

                dragging = False
                dragging_piece = None
                dragging_piece_key = None
                dragging_from_square = None
                drag_start_pos = None

                if is_ai and board.turn == chess.BLACK:
                    best_move = engine.get_best_move(board)
                    if best_move and best_move in board.legal_moves:
                        piece_key = f"{'w' if board.piece_at(best_move.from_square).color == chess.WHITE else 'b'}{board.piece_at(best_move.from_square).symbol().upper()}"
                        animate_move(screen, best_move.from_square, best_move.to_square,
                                     piece_key, board.copy(), draw_board, draw_pieces)
                        board.push(best_move)
                        last_move_square = best_move.to_square

        draw_board(screen, board, selected_square, last_move_square, flipped)
        if dragging and dragging_from_square is not None:
            temp_board = board.copy()
            temp_board.remove_piece_at(dragging_from_square)
            draw_pieces(screen, temp_board, flipped)
        else:
            draw_pieces(screen, board, flipped)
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
            pygame.time.wait(2000)
            winner = "White" if board.turn == chess.BLACK else "Black"
            show_game_over_popup(screen, winner)
            running = False

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    import menu
    menu.drawMenu()
