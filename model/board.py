class RoundPiece:
    def __init__(self, color):
        self.color = color  # black or white


class Board:
    def __init__(self):
        # 3x3 board
        self.grid = [[None for _ in range(3)] for _ in range(3)]
        # self.grid = [
        #     ["black", "empty", "white"],
        #     ["white", "black", "white"],
        #     ["black", None, None]
        # ]