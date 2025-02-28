import pygame
import chess
from config import SQUARE_SIZE, LIGHT_BROWN, DARK_BROWN, HIGHLIGHT_COLOR, ANIMATION_SPEED
from menu import drawMenu

piece_images = {}

def init_game():
    global piece_images
    pieces = ['bP', 'bR', 'bN', 'bB', 'bQ', 'bK', 'wP', 'wR', 'wN', 'wB', 'wQ', 'wK']
    for piece in pieces:
        try:
            image = pygame.image.load(f'assets/piece_images/{piece}.png')
            piece_images[piece] = pygame.transform.smoothscale(image, (SQUARE_SIZE - 10, SQUARE_SIZE - 10))  # Resize for better fit
        except pygame.error:
            print(f"Warning: Could not load image {piece}.png")

def draw_board(screen):
    for row in range(8):
        for col in range(8):
            color = LIGHT_BROWN if (row + col) % 2 == 0 else DARK_BROWN
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_pieces(screen, board):
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece:
            piece_key = f"{'w' if piece.color == chess.WHITE else 'b'}{piece.symbol().upper()}"
            if piece_key in piece_images:
                col, row = chess.square_file(square), 7 - chess.square_rank(square)
                piece_image = piece_images[piece_key]
                piece_rect = piece_image.get_rect(center=(col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2))
                screen.blit(piece_image, piece_rect)

def animate_move(screen, start_square, end_square, piece_key, board):
    start_col, start_row = chess.square_file(start_square), 7 - chess.square_rank(start_square)
    end_col, end_row = chess.square_file(end_square), 7 - chess.square_rank(end_square)

    start_x, start_y = start_col * SQUARE_SIZE + SQUARE_SIZE // 2, start_row * SQUARE_SIZE + SQUARE_SIZE // 2
    end_x, end_y = end_col * SQUARE_SIZE + SQUARE_SIZE // 2, end_row * SQUARE_SIZE + SQUARE_SIZE // 2

    piece_image = piece_images.get(piece_key)
    if not piece_image:
        return

    piece_rect = piece_image.get_rect()

    for i in range(1, ANIMATION_SPEED + 1):
        alpha = i / ANIMATION_SPEED
        x = (1 - alpha) * start_x + alpha * end_x - piece_rect.width // 2
        y = (1 - alpha) * start_y + alpha * end_y - piece_rect.height // 2

        draw_board(screen)
        draw_pieces(screen, board)  
        screen.blit(piece_image, (x, y))
        pygame.display.flip()
        pygame.time.delay(20)
        
def show_game_over_popup(screen, winner):
    font = pygame.font.Font(None, 48)
    message = f"Game Over! {winner} wins!"
    text_surface = font.render(message, True, (255, 0, 0))
    text_rect = text_surface.get_rect(center=(4 * SQUARE_SIZE, 4 * SQUARE_SIZE))
    screen.fill((0, 0, 0))
    screen.blit(text_surface, text_rect)
    pygame.display.flip()
    pygame.time.wait(3000)

def highlight_checkmated_king(screen, board):
    king_square = next(
        (sq for sq in chess.SQUARES if board.piece_at(sq) and 
         board.piece_at(sq).piece_type == chess.KING and board.piece_at(sq).color == board.turn),
        None
    )
    if king_square is not None:
        king_col, king_row = chess.square_file(king_square), 7 - chess.square_rank(king_square)
        
        # Load the checkmate icon image. You might want to load and cache this once elsewhere.
        try:
            checkmate_icon = pygame.image.load('images/checkmate_icon.png')
        except pygame.error:
            print("Error loading checkmate icon image.")
            return
        
        # Scale the icon to be a fraction (e.g., 1/3) of the square size.
        icon_size = SQUARE_SIZE // 2.8
        checkmate_icon = pygame.transform.smoothscale(checkmate_icon, (icon_size, icon_size))
        
        # Position the icon in the top-right corner of the king's square.
        icon_x = king_col * SQUARE_SIZE + SQUARE_SIZE - icon_size
        icon_y = king_row * SQUARE_SIZE  # top of the square
        screen.blit(checkmate_icon, (icon_x, icon_y))

        
def main():
    screen = pygame.display.set_mode((8 * SQUARE_SIZE, 8 * SQUARE_SIZE))
    pygame.display.set_caption("Chess Game")
    init_game()
    
    board = chess.Board()
    selected_square = None
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                col, row = x // SQUARE_SIZE, y // SQUARE_SIZE
                square = chess.square(col, 7 - row)

                if selected_square is None:
                    if board.piece_at(square):  
                        selected_square = square
                else:
                    move = chess.Move(selected_square, square)
                    if move in board.legal_moves:
                        piece = board.piece_at(selected_square)
                        if piece:
                            piece_key = f"{'w' if piece.color == chess.WHITE else 'b'}{piece.symbol().upper()}"
                            board_copy = board.copy()
                            animate_move(screen, selected_square, square, piece_key, board_copy)
                        board.push(move)
                        if board.is_checkmate():
                            game_over_pop_up(screen, "Checkmate by " + ("White" if board.turn == chess.BLACK else "Black"))
                            pygame.time.wait(100000)  # Wait a bit before closing
                            running = False
                        elif board.is_stalemate():
                            game_over_pop_up(screen, "Stalemate")
                            running = False
                    selected_square = None

        draw_board(screen)
        draw_pieces(screen, board)
        pygame.display.flip()

    pygame.display.quit()

if __name__ == "__main__":
    main()
