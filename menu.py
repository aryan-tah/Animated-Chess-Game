import pygame
from config import SQUARE_SIZE, MENU_BACKG_COLOR, HIGHLIGHT_COLOR

pygame.init()
buttonFont = pygame.font.Font(None, 40)

def drawButton(screen, center, text, size=(350, 100)):
    width, height = size
    x = center[0] - width // 2
    y = center[1] - height // 2
    button_rect = pygame.Rect(x, y, width, height)
    if button_rect.collidepoint(pygame.mouse.get_pos()):
        BUTTON_COLOR = HIGHLIGHT_COLOR
    else:
        BUTTON_COLOR = (217, 217, 217)
    pygame.draw.rect(screen, BUTTON_COLOR, button_rect, border_radius=8)
    text_surface = buttonFont.render(text, True, (0, 0, 0))
    text_rect = text_surface.get_rect(center=button_rect.center)
    screen.blit(text_surface, text_rect)
    return button_rect

def drawMenu():
    screen = pygame.display.set_mode((11 * SQUARE_SIZE, 8 * SQUARE_SIZE))
    pygame.display.set_caption('CHESS GAME - MAIN MENU')
    try:
        menuImage = pygame.image.load('images/chess_image.png')
    except Exception as e:
        print("Error loading image:", e)
        menuImage = None

    running = True
    while running:
        screen.fill(MENU_BACKG_COLOR)
        if menuImage:
            # Center the image horizontally (shifted slightly to the right)
            img = pygame.transform.scale(menuImage, (400, 500))
            img_rect = img.get_rect(center=(screen.get_width()//2 + 200, screen.get_height()//2))
            screen.blit(img, img_rect)
        # Center the main menu buttons.
        play_button = drawButton(screen, (screen.get_width()//2 - 200, screen.get_height()//2 - 100), 'PLAY')
        history_button = drawButton(screen, (screen.get_width()//2 - 200, screen.get_height()//2 + 50), 'MATCH HISTORY')
        exit_button = drawButton(screen, (screen.get_width()//2 - 200, screen.get_height()//2 + 200), 'EXIT')

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if play_button.collidepoint(event.pos):
                    drawModeMenu(screen)
                elif exit_button.collidepoint(event.pos):
                    running = False
        pygame.display.update()

def drawModeMenu(screen):
    pygame.display.set_caption("Select Game Mode")
    running = True
    while running:
        screen.fill(MENU_BACKG_COLOR)
        width, height = screen.get_size()
        onevone_button = drawButton(screen, (width//2, height//2 - 80), "1v1")
        ai_button = drawButton(screen, (width//2, height//2 + 40), "AI Player")
        back_button = drawButton(screen, (width//2, height//2 + 180), "Back", size=(200, 80))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                return
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if onevone_button.collidepoint(event.pos):
                    import onevone
                    onevone.main()
                elif ai_button.collidepoint(event.pos):
                    import stockfish
                    stockfish.main()
                elif back_button.collidepoint(event.pos):
                    running = False
                    return
        pygame.display.update()

if __name__ == "__main__":
    drawMenu()
