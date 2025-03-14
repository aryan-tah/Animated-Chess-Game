import pygame
import chess
import json
from config import SQUARE_SIZE, MENU_BACKG_COLOR
from chess_game import init_game, draw_board, draw_pieces
from animation import animate_move  # Adjust the import if needed

def load_match_history():
    try:
        with open("match_history.txt", "r") as file:
            history = json.load(file)
    except Exception:
        history = []
    return history

def draw_button(screen, rect, text, font, mouse_pos):
    color = (200, 200, 200) if rect.collidepoint(mouse_pos) else (150, 150, 150)
    pygame.draw.rect(screen, color, rect, border_radius=8)
    text_surface = font.render(text, True, (0, 0, 0))
    text_rect = text_surface.get_rect(center=rect.center)
    screen.blit(text_surface, text_rect)

def replay_match(screen, match):
    pygame.display.set_caption("Replay Match")
    clock = pygame.time.Clock()
    board = chess.Board()
    moves = match.get("moves", [])
    current_move_index = 0
    font = pygame.font.Font(None, 24)
    replaying = True

    while replaying:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    if current_move_index < len(moves):
                        move = chess.Move.from_uci(moves[current_move_index])
                        piece = board.piece_at(move.from_square)
                        if piece:
                            piece_key = f"{'w' if piece.color == chess.WHITE else 'b'}{piece.symbol().upper()}"
                            animate_move(screen, move.from_square, move.to_square, piece_key, board.copy(), draw_board, draw_pieces)
                        board.push(move)
                        current_move_index += 1
                elif event.key == pygame.K_LEFT:
                    if current_move_index > 0:
                        board = chess.Board()
                        current_move_index -= 1
                        for i in range(current_move_index):
                            move = chess.Move.from_uci(moves[i])
                            board.push(move)
                elif event.key == pygame.K_ESCAPE:
                    replaying = False

        screen.fill((0, 0, 0))
        draw_board(screen)
        draw_pieces(screen, board)
        instruction = "Left/Right: Navigate moves   |   ESC: Return to History"
        instruction_surface = font.render(instruction, True, (255, 255, 255))
        screen.blit(instruction_surface, (10, screen.get_height() - 30))
        
        pygame.display.flip()
        clock.tick(30)

def match_history_menu(screen):
    """Display the match history menu with buttons for each match."""
    pygame.display.set_caption("Match History Viewer")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    matches = load_match_history()
    buttons = []
    button_width, button_height = 450, 50 
    gap = 20
    start_y = 100

    if not matches:
        screen.fill(MENU_BACKG_COLOR)
        message_font = pygame.font.Font(None, 36)
        message1 = "Looks like you haven't played any matches yet."
        message2 = "Go on and play!"
        
        message_surface1 = message_font.render(message1, True, (255, 255, 255))
        message_surface2 = message_font.render(message2, True, (255, 255, 255))
        
        message_rect1 = message_surface1.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 - 20))
        message_rect2 = message_surface2.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 20))
        
        screen.blit(message_surface1, message_rect1)
        screen.blit(message_surface2, message_rect2)
        
        pygame.display.flip()
        pygame.time.delay(4000)  
        return

    for i, match in enumerate(matches):
        x = (screen.get_width() - button_width) // 2
        y = start_y + i * (button_height + gap)
        rect = pygame.Rect(x, y, button_width, button_height)
        is_ai = match.get("is_ai", False)
        raw_winner = match.get("winner", "Unknown")

        if is_ai:
            if raw_winner == "Black":
                engine_level = match.get("engine_level", "N/A")
                display_winner = f"AI (Level {engine_level})"
            elif raw_winner == "White":
                display_winner = "Player"
            else:
                display_winner = raw_winner
        else:
            display_winner = raw_winner

        buttons.append((rect, f"Match {i+1} - Winner: {display_winner}"))
    
    back_button_width = 200
    back_button_rect = pygame.Rect((screen.get_width() - back_button_width) // 2, start_y + len(matches) * (button_height + gap) + 40, back_button_width, button_height)
    
    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        screen.fill(MENU_BACKG_COLOR)
        title_font = pygame.font.Font(None, 48)
        title_surface = title_font.render("Match History", True, (255, 255, 255))
        title_rect = title_surface.get_rect(center=(screen.get_width() // 2, 50))
        screen.blit(title_surface, title_rect)

        for rect, text in buttons:
            draw_button(screen, rect, text, font, mouse_pos)
        
        draw_button(screen, back_button_rect, "Back", font, mouse_pos)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                return
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i, (rect, _) in enumerate(buttons):
                    if rect.collidepoint(event.pos):
                        replay_match(screen, matches[i])
                if back_button_rect.collidepoint(event.pos):
                    return  # Go back to the main menu
        
        pygame.display.flip()
        clock.tick(30)

def main():
    pygame.init()
    init_game()  
    screen = pygame.display.set_mode((8 * SQUARE_SIZE, 8 * SQUARE_SIZE))
    match_history_menu(screen)

if __name__ == "__main__":
    main()
