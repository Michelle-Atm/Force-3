from .board import Board, RoundPiece


class GameModel:
    def __init__(self):
        self.board = Board()
        self.players = {
            "black": [RoundPiece("black") for _ in range(3)],
            "white": [RoundPiece("white") for _ in range(3)],
        }
        self.available = {
            "black": self.players["black"][:],
            "white": self.players["white"][:],
        }
        self.current_color = None # current color piece
        self.mode = None  # current game mode

    # TODO : Move Logic

    # TODO : Implement AI
