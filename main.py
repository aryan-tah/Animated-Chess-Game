import pygame
import chess
import math
import json
from config import SQUARE_SIZE, CHESS_ENGINE_PATH
from board import draw_board
from pieces import draw_pieces, load_pieces, piece_images
from animation import animate_move
from pygame import mixer
from create_arrows import draw_arrows 
from promotion import promotion_screen





def store_match_history(move_stack, winner, is_ai, engine_skill):
    moves = []
    for move in move_stack:
        moves.append(move.uci())

    match_history = {
        "winner": winner,
        "moves": moves,
        "is_ai": is_ai,
        "engine_level": engine_skill
    }

    try:
        with open("match_history.txt", "r") as file:
            full_match_history = json.load(file)  
    except (FileNotFoundError, json.JSONDecodeError):
        full_match_history = []

    full_match_history.append(match_history)

    with open("match_history.txt", "w") as file:
        json.dump(full_match_history, file, indent=4)

def get_board_square(pos, flipped):
    mouse_x, mouse_y = pos
    col = mouse_x // SQUARE_SIZE
    row = mouse_y // SQUARE_SIZE
    if flipped:
        col = 7 - col
        row = 7 - row
    return chess.square(col, 7 - row)

def square_to_pixel(square, flipped):
    file = chess.square_file(square)
    rank = chess.square_rank(square)
    if flipped:
        # When flipped, reverse file and draw rank from the top.
        x = (7 - file) * SQUARE_SIZE
        y = rank * SQUARE_SIZE
    else:
        # Normal orientation: file increases to the right, rank drawn from the bottom.
        x = file * SQUARE_SIZE
        y = (7 - rank) * SQUARE_SIZE
    return x, y


def run_game(is_ai=False, engine_path=None, engine_skill=2):
    mixer.init() 
    move_sound = mixer.Sound("assets/audio/move_piece.mp3")
    capture_sound = mixer.Sound("assets/audio/capture_piece.mp3")
    check_sound = mixer.Sound("assets/audio/check.mp3")
    checkmate_sound = mixer.Sound("assets/audio/game_end.mp3")
    castle_sound = mixer.Sound("assets/audio/castle.mp3")
    pygame.init()
    screen = pygame.display.set_mode((8 * SQUARE_SIZE, 8 * SQUARE_SIZE))
    clock = pygame.time.Clock()
    load_pieces()


    
    if is_ai:
        from ChessEngine import ChessEngine
        engine = ChessEngine(CHESS_ENGINE_PATH)
        engine.set_skill_level(engine_skill)

    board = chess.Board()
    selected_square = None
    last_move_square = None
    dragging = False
    drag_start_pos = None
    dragged = False
    dragging_piece = None
    dragging_piece_key = None
    dragging_from_square = None
    dragging_offset_x = 0
    dragging_offset_y = 0
    flipped = False  
    DRAG_THRESHOLD = 10
    check_square = None
    arrows = []           
    arrow_dragging = False
    arrow_start_square = None

    running = True

    def promotion_piece(selected_piece):
        if selected_piece == 5:
            move = chess.Move(dragging_from_square, target_square, promotion=chess.QUEEN)
        elif selected_piece == 4:
            move = chess.Move(dragging_from_square, target_square, promotion=chess.ROOK)
        elif selected_piece == 3:
            move = chess.Move(dragging_from_square, target_square, promotion=chess.BISHOP)
        elif selected_piece == 2:
            move = chess.Move(dragging_from_square, target_square, promotion=chess.KNIGHT)
        else:
            move = chess.Move(dragging_from_square, target_square)
    while running:
        check_square = None

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            # Left-click: handle piece dragging/moving.
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                drag_start_pos = event.pos
                dragged = False
                square_clicked = get_board_square(event.pos, flipped)
                if selected_square is not None:
                    dragging = True
                    dragging_from_square = selected_square
                    dragging_piece = board.piece_at(selected_square)
                    if dragging_piece:
                        dragging_piece_key = f"{'w' if dragging_piece.color == chess.WHITE else 'b'}{dragging_piece.symbol().upper()}"
                    else:
                        dragging_piece_key = None
                    square_top_left = square_to_pixel(selected_square, flipped)
                    dragging_offset_x = event.pos[0] - square_top_left[0]
                    dragging_offset_y = event.pos[1] - square_top_left[1]
                else:
                    piece = board.piece_at(square_clicked)
                    if piece and piece.color == board.turn:
                        dragging = True
                        dragging_from_square = square_clicked
                        dragging_piece = piece
                        dragging_piece_key = f"{'w' if piece.color == chess.WHITE else 'b'}{piece.symbol().upper()}"
                        square_top_left = square_to_pixel(square_clicked, flipped)
                        dragging_offset_x = event.pos[0] - square_top_left[0]
                        dragging_offset_y = event.pos[1] - square_top_left[1]

            # Right-click: start arrow drawing.
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                arrow_start_square = get_board_square(event.pos, flipped)
                arrow_dragging = True

            elif event.type == pygame.MOUSEMOTION:
                if dragging and drag_start_pos:
                    dx = event.pos[0] - drag_start_pos[0]
                    dy = event.pos[1] - drag_start_pos[1]
                    if (dx**2 + dy**2)**0.5 > DRAG_THRESHOLD:
                        dragged = True
                # Arrow preview will be drawn later in the main loop.

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    drag_end_pos = event.pos
                    if drag_start_pos:
                        dx = drag_end_pos[0] - drag_start_pos[0]
                        dy = drag_end_pos[1] - drag_start_pos[1]
                        dist = (dx**2 + dy**2)**0.5
                    else:
                        dist = 0

                    target_square = get_board_square(event.pos, flipped)

                    def play_sound(is_capture, is_castling):
                        if board.is_check():
                            return check_sound
                        elif is_castling:
                            return castle_sound
                        elif is_capture:
                            return capture_sound
                        else:
                            return move_sound
                        

                    if dragging:
                        if dragged:
                            # Drag-and-drop move.
                            move = chess.Move(dragging_from_square, target_square)
                            piece = board.piece_at(dragging_from_square)
                            if move in board.legal_moves:
                                is_capture = board.is_capture(move)
                                is_castling = board.is_castling(move)
                                board.push(move)
                                move_stack = board.move_stack
                                sound = play_sound(is_capture, is_castling)
                                sound.play()
                                if board.is_check():
                                    check_square = board.king(board.turn)
                                last_move_square = target_square
                                if not is_ai:
                                    flipped = not flipped
                                selected_square = None
                            else:
                                if piece and piece.piece_type == chess.PAWN:                                  
                                    last_move_file = chess.square_file(move.from_square)
                                    last_move_rank = chess.square_rank(move.from_square)
                                    target_rank = chess.square_rank(target_square)
                                    target_square_name = chess.square_name(target_square)
                                    target_file = chess.square_file(target_square)
                                    target_piece = board.piece_at(target_square)
                                    if target_rank == 0 or target_rank == 7:  # Last rank for white or black                                        
                                        if piece.color == chess.WHITE:
                                            if target_piece:
                                                if (target_rank == last_move_rank + 1):
                                                    if (target_file == last_move_file + 1 or target_file == last_move_file - 1):
                                                        if target_piece.color == chess.BLACK:                                                  
                                                            sound = play_sound(is_capture, is_castling)
                                                            sound.play()
                                                            selected_piece= promotion_screen(screen, piece.color)
                                                            print("Selected piece number: ",selected_piece)
                                                            if selected_piece == 5:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.QUEEN)
                                                            elif selected_piece == 4:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.ROOK)
                                                            elif selected_piece == 3:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.BISHOP)
                                                            elif selected_piece == 2:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.KNIGHT)
                                                            board.push(move)
                                                            move_stack = board.move_stack
                                                            
                                                            if board.is_check():
                                                                check_square = board.king(board.turn)
                                                            last_move_square = target_square
                                                            if not is_ai:
                                                                flipped = not flipped
                                                            selected_square = None
                                                    else:
                                                
                                                        if((target_file == last_move_file)):
                                                    
                                                            sound = play_sound(is_capture, is_castling)
                                                            sound.play()
                                                            selected_piece= promotion_screen(screen, piece.color)
                                                            print("Selected piece number: ",selected_piece)
                                                            if selected_piece == 5:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.QUEEN)
                                                            elif selected_piece == 4:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.ROOK)
                                                            elif selected_piece == 3:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.BISHOP)
                                                            elif selected_piece == 2:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.KNIGHT)
                                                            board.push(move)
                                                            move_stack = board.move_stack
                                                            
                                                            if board.is_check():
                                                                check_square = board.king(board.turn)
                                                            last_move_square = target_square
                                                            if not is_ai:
                                                                flipped = not flipped
                                                            selected_square = None
                                        else:
                                            if (target_rank == last_move_rank - 1):
                                                
                                                    if (target_file == last_move_file + 1 or target_file == last_move_file - 1):
                                                        if target_piece.color == chess.WHITE:
                                                    
                                                            sound = play_sound(is_capture, is_castling)
                                                            sound.play()
                                                            selected_piece= promotion_screen(screen, piece.color)
                                                            print("Selected piece number: ",selected_piece)
                                                            if selected_piece == 5:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.QUEEN)
                                                            elif selected_piece == 4:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.ROOK)
                                                            elif selected_piece == 3:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.BISHOP)
                                                            elif selected_piece == 2:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.KNIGHT)
                                                            board.push(move)
                                                            move_stack = board.move_stack
                                                            
                                                            if board.is_check():
                                                                check_square = board.king(board.turn)
                                                            last_move_square = target_square
                                                            if not is_ai:
                                                                flipped = not flipped
                                                            selected_square = None
                                                    else:
                                                
                                                        if((target_file == last_move_file)):
                                                    
                                                            sound = play_sound(is_capture, is_castling)
                                                            sound.play()
                                                            selected_piece= promotion_screen(screen, piece.color)
                                                            



                                                            print("Selected piece number: ",selected_piece)
                                                            if selected_piece == 5:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.QUEEN)
                                                            elif selected_piece == 4:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.ROOK)
                                                            elif selected_piece == 3:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.BISHOP)
                                                            elif selected_piece == 2:
                                                                move = chess.Move(dragging_from_square, target_square, promotion=chess.KNIGHT)
                                                            board.push(move)
                                                            move_stack = board.move_stack
                                                            if board.is_check():
                                                                check_square = board.king(board.turn)
                                                            last_move_square = target_square
                                                            if not is_ai:
                                                                flipped = not flipped
                                                            selected_square = None

                                        
                        else:
                            arrows.clear()
                            # Click: toggle selection or attempt move.
                            if target_square == dragging_from_square:
                                selected_square = None if selected_square == dragging_from_square else dragging_from_square
                            else:
                                move = chess.Move(dragging_from_square, target_square)                                                              
                                if move in board.legal_moves:
                                    
                                    is_capture = board.is_capture(move)
                                    is_castling = board.is_castling(move)
                                    animate_move(screen, dragging_from_square, target_square,
                                                 dragging_piece_key, board.copy(), draw_board, draw_pieces)
                                    pygame.display.flip()
                                    pygame.time.wait(50)
                                    board.push(move)
                                    move_stack = board.move_stack
                                    sound = play_sound(is_capture, is_castling)
                                    sound.play()
                                    if board.is_check():
                                        check_square = board.king(board.turn)
                                    last_move_square = target_square
                                    if not is_ai:
                                        flipped = not flipped
                                    selected_square = None
                        # Reset left-click dragging variables.
                        dragging = False
                        dragging_piece = None
                        dragging_piece_key = None
                        dragging_from_square = None
                        drag_start_pos = None
                        dragged = False

                        arrows.clear()

                        if is_ai and board.turn == chess.BLACK:
                            best_move = engine.get_best_move(board)
                            if best_move and best_move in board.legal_moves:
                                is_capture = board.is_capture(best_move)
                                is_castling = board.is_castling(best_move)
                                piece_key = f"{'w' if board.piece_at(best_move.from_square).color == chess.WHITE else 'b'}{board.piece_at(best_move.from_square).symbol().upper()}"
                                animate_move(screen, best_move.from_square, best_move.to_square,
                                             piece_key, board.copy(), draw_board, draw_pieces)
                                pygame.display.flip()
                                pygame.time.wait(50)
                                board.push(best_move)
                                move_stack = board.move_stack
                                sound = play_sound(is_capture, is_castling)
                                sound.play()
                                if board.is_check():
                                    check_square = board.king(board.turn)
                                last_move_square = best_move.to_square

                elif event.button == 3:
                    # Finalize arrow drawing.
                    if arrow_dragging:
                        arrow_end_square = get_board_square(event.pos, flipped)
                        if arrow_start_square != arrow_end_square:
                            arrows.append((arrow_start_square, arrow_end_square))
                        arrow_dragging = False
                        arrow_start_square = None

        # Draw board and pieces.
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
                
        # Highlight king in check.
        if check_square is not None:
            file = chess.square_file(check_square)
            rank = chess.square_rank(check_square)
            if board.turn == chess.BLACK:
                col = 7 - file
                row = rank
            else:
                col = file
                row = 7 - rank
            rect = pygame.Rect(col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE)
            pygame.draw.rect(screen, (255, 0, 0), rect, 4)

        # End-of-game: checkmate.
        if board.is_checkmate():
            from chess_game import highlight_checkmated_king, show_game_over_popup
            highlight_checkmated_king(screen, board)
            checkmate_sound.play()
            pygame.display.flip()
            pygame.time.wait(2000)
            winner = "White" if board.turn == chess.BLACK else "Black"
            store_match_history(board.move_stack, winner, is_ai, engine_skill)
            show_game_over_popup(screen, winner)
            running = False

        # Draw finalized arrows.
        draw_arrows(screen, arrows, flipped=flipped)
        # Draw preview arrow (while right-click dragging).
        if arrow_dragging and arrow_start_square is not None:
            preview_end = get_board_square(pygame.mouse.get_pos(), flipped)
            draw_arrows(screen, [(arrow_start_square, preview_end)], flipped=flipped)

        pygame.display.flip()
        clock.tick(120)

if __name__ == "__main__":
    import menu
    menu.drawMenu()
