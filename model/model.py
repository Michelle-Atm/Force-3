from .board import Board, RoundPiece

class GameModel:
    def __init__(self):
        self.board = Board()
        self.players = {
            "blue": [RoundPiece("blue") for _ in range(3)],
            "red": [RoundPiece("red") for _ in range(3)],
        }
        self.available = {
            "blue": self.players["blue"][:],
            "red": self.players["red"][:],
        }
        self.current = "blue"
