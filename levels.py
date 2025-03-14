import pygame
import sys
from main import run_game
from config import SQUARE_SIZE, HIGHLIGHT_COLOR

pygame.init()

def ensure_display():
    if not pygame.display.get_init():
        pygame.display.init()
    return pygame.display.set_mode((11 * SQUARE_SIZE, 8 * SQUARE_SIZE))


def start_level(level):
    if level == 1:
        run_game(is_ai=True, engine_skill=1)
    elif level == 2:
        run_game(is_ai=True, engine_skill=2)
    elif level == 3:
        run_game(is_ai=True, engine_skill=3)

def levels_screen():
    

    # Screen dimensions
    SCREEN_WIDTH = 11 * SQUARE_SIZE
    BUTTON_WIDTH = 300
    BUTTON_HEIGHT = 80
    BLACK = (0, 0, 0)
    GRAY = (200, 200, 200)

    # Set up the display
    screen = ensure_display()
    pygame.display.set_caption("Chess Levels")

    # Font
    font = pygame.font.Font(None, 36)

    def draw_button(text, x, y, width, height):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        if x <= mouse_x <= x + width and y <= mouse_y <= y + height:
            color = HIGHLIGHT_COLOR
        else:
            color = GRAY
        pygame.draw.rect(screen, color, (x, y, width, height), border_radius=8)
        text_surface = font.render(text, True, BLACK)
        text_rect = text_surface.get_rect(center=(x + width // 2, y + height // 2))
        screen.blit(text_surface, text_rect)


    running = True
    while running:
        screen.fill(BLACK)
        # Draw buttons
        draw_button("Level 1", ((SCREEN_WIDTH) - BUTTON_WIDTH) // 2, 150, BUTTON_WIDTH, BUTTON_HEIGHT)
        draw_button("Level 2", (SCREEN_WIDTH - BUTTON_WIDTH) // 2, 270, BUTTON_WIDTH, BUTTON_HEIGHT)
        draw_button("Level 3", (SCREEN_WIDTH - BUTTON_WIDTH) // 2, 390, BUTTON_WIDTH, BUTTON_HEIGHT)
        draw_button("Back", (SCREEN_WIDTH - (BUTTON_WIDTH - 50)) // 2, 520, (BUTTON_WIDTH - 50), (BUTTON_HEIGHT - 20))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_x, mouse_y = event.pos
                if (SCREEN_WIDTH - BUTTON_WIDTH) // 2 <= mouse_x <= (SCREEN_WIDTH + BUTTON_WIDTH) // 2:
                    if 150 <= mouse_y <= 150 + BUTTON_HEIGHT:
                        start_level(1)
                        pygame.event.clear()
                        screen = ensure_display()
                    elif 250 <= mouse_y <= 270 + BUTTON_HEIGHT:
                        start_level(2)
                        pygame.event.clear()
                        screen = ensure_display()
                    elif 350 <= mouse_y <= 390 + BUTTON_HEIGHT:
                        start_level(3)
                        pygame.event.clear()
                        screen = ensure_display()
                    elif 500 <= mouse_y <= 520 + (BUTTON_HEIGHT - 20):
                        running = False
                        return
        pygame.display.flip()

if __name__ == "__main__":
    levels_screen()