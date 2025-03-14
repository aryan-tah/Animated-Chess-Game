import pygame
import chess



def promotion_screen(screen, color_pieces):
    """Display a promotion menu and return the selected piece type."""
    # Define the promotion options
    promotion_pieces = {
        "Q": chess.QUEEN,
        "R": chess.ROOK,
        "B": chess.BISHOP,
        "N": chess.KNIGHT
    }

    # Set up the screen
    screen_width, screen_height = screen.get_size()
    font = pygame.font.Font(None, 48)
    text = font.render("Select a piece for promotion:", True, (255, 255, 255) if color_pieces == chess.WHITE else (0, 0, 0))

    # Center the text
    text_rect = text.get_rect(center=(screen_width // 2, 50))
    screen.fill((0, 0, 0) if color_pieces == chess.WHITE else (255, 255, 255))
    screen.blit(text, text_rect)

    # Load piece images (you need to have these images in your assets folder)
    piece_images = {}
    for piece in promotion_pieces.keys():
        if color_pieces == chess.WHITE:
            image_path = f"assets/piece_images/w{piece}.png"
        else:
            image_path = f"assets/piece_images/b{piece}.png"
        piece_images[piece] = pygame.image.load(image_path)
        piece_images[piece] = pygame.transform.scale(piece_images[piece], (80, 80))

    # Display the options in the center
    options = list(promotion_pieces.keys())
    total_width = len(options) * 100 - 20  # Total width of all images with spacing
    start_x = (screen_width - total_width) // 2  # Starting x-coordinate to center the images
    y = screen_height // 2  # Center the images vertically

    for i, piece in enumerate(options):
        x = start_x + i * 100
        screen.blit(piece_images[piece], (x, y))
        label = font.render(piece, True, (255, 255, 255) if color_pieces == chess.WHITE else (0, 0, 0))
        label_rect = label.get_rect(center=(x + 40, y + 100))  # Center the label below the image
        screen.blit(label, label_rect)

    pygame.display.flip()

    # Wait for user input
    selected_piece = None
    while selected_piece not in promotion_pieces:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                for i, piece in enumerate(options):
                    rect = pygame.Rect(start_x + i * 100, y, 80, 80)
                    if rect.collidepoint(x, y):
                        selected_piece = piece
                        break

    return promotion_pieces[selected_piece]

# Example usage
if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((500, 300))
    pygame.display.set_caption("Pawn Promotion")
    selected_piece = promotion_screen(screen)
    print(f"Selected piece for promotion: {selected_piece}")
    pygame.quit()