import chess.engine

class ChessEngine:
    def __init__(self, path_to_engine):
        self.engine = chess.engine.SimpleEngine.popen_uci(path_to_engine)

    def get_best_move(self, board, time_limit=0.1):
        result = self.engine.play(board, chess.engine.Limit(time=time_limit))
        return result.move

    def set_skill_level(self, level):
        self.engine.configure({"Skill Level": level})

    def quit(self):
        self.engine.quit()



