class Board:
    def __init__(self):
        # 3x3 board
        self.grid = [[None for _ in range(3)] for _ in range(3)]
        self.grid[0][0] = "empty"
