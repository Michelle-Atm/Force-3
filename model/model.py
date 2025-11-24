from . import board
from .board import *


class GameModel:
    def __init__(self):
        self.board = Board()
        self.players = {
            "black": ["black" for _ in range(3)],
            "white": ["white" for _ in range(3)],
        }

        self.color = None # Whose turn it is
        self.mode = None  # current game mode (1vCPU, 1v2, CPUvCPU)

        # Déplacement d'un pion rond déjà en place
        self.dragging = False
        self.drag_origin = None  # (row, col)
        self.drag_offset = (0, 0)
        self.drag_pixel_pos = None
