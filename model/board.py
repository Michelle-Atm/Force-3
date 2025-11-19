class RoundPiece:
    def __init__(self, color):
        self.color = color  # blue or red


class Board:
    def __init__(self):
        # 3x3 board
        self.grid = [[None for _ in range(3)] for _ in range(3)]
        self.empty_cell = (1, 1)  # center empty at start
