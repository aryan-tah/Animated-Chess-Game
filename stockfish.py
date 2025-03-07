from main import run_game
from config import CHESS_ENGINE_PATH
def main():
    run_game(is_ai=True, engine_path=CHESS_ENGINE_PATH, engine_skill=2)

if __name__ == "__main__":
    main()
