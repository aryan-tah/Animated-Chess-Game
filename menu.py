import pygame
from config import SQUARE_SIZE
from config import MENU_BACKG_COLOR
from config import HIGHLIGHT_COLOR
from main import main

pygame.init()

# We define the button font
buttonFont = pygame.font.Font(None, 40)

# Draws the buttons for main menu
def drawButton(screen, x, y, text):
    button_rect = pygame.Rect(x, y, 350, 100)
    if(button_rect.collidepoint(pygame.mouse.get_pos())):
        BUTTON_COLOR = HIGHLIGHT_COLOR
    else:
        BUTTON_COLOR = (217, 217, 217)
    pygame.draw.rect(screen, BUTTON_COLOR, button_rect, border_radius= 8)
    text_surface = buttonFont.render(text, True, (0, 0, 0))
    text_rect = text_surface.get_rect(center = button_rect.center)
    screen.blit(text_surface, text_rect)
    return text_rect

# Calls the main menu
def drawMenu():
    menuScreen = pygame.display.set_mode((11 * SQUARE_SIZE, 8 * SQUARE_SIZE))
    pygame.display.set_caption('CHESS GAME - MAIN MENU')
    
    try:
        menuImage = pygame.image.load('images/chess_image.png')
    except:
        print("An error occured while loading the image")

    running = True

    while running:
        menuScreen.fill(MENU_BACKG_COLOR)
        menuScreen.blit(pygame.transform.scale(menuImage, (400, 500)), (450, 70))

        play_button = drawButton(menuScreen, 50, 120, 'PLAY')
        history_button = drawButton(menuScreen, 50, 270, 'MATCH HISTORY')
        exit_button = drawButton(menuScreen, 50, 420, 'EXIT')

            # If the user presses the X button, the window is closed
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if(play_button.collidepoint(pygame.mouse.get_pos())):
                    main()
                    drawMenu()
                    running = False
                elif(exit_button.collidepoint(pygame.mouse.get_pos())):
                    running = False
        pygame.display.update()
if __name__ == "__main__":
    drawMenu()