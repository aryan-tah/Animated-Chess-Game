import os

SQUARE_SIZE = 80
LIGHT_BROWN = (240, 217, 181)
DARK_BROWN = (181, 136, 99)
ANIMATION_SPEED = 12  # Lower = Faster ;)
HIGHLIGHT_COLOR = (205, 182, 143)
CHECKMATE_COLOR = (255, 0, 0)
MENU_BACKG_COLOR = (21, 11, 11)

# Read CHESS_ENGINE_PATH from environment variable, provide a default or raise an error if not set
CHESS_ENGINE_PATH = os.getenv("CHESS_ENGINE_PATH", "default stockfish path")   

if not os.path.isfile(CHESS_ENGINE_PATH):
    raise ValueError("CHESS_ENGINE_PATH environment variable is not set or the path is invalid.")