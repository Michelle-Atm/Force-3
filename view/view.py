import pygame

class GameView:
    def __init__(self, screen, model):
        self.screen = screen
        self.model = model
        self.tile_size = 120
        self.clock = pygame.time.Clock()

    def draw(self):
        """
        Draw the board view
        """
        self.screen.fill((0, 0, 0))

#        board = self.model.board.grid

        board = [
            ["blue", None, "red"],
            ["red", "blue", "red"],
            ["blue", None, None]
        ]

        rows, cols = len(board), len(board[0])

        board_width = cols * self.tile_size
        board_height = rows * self.tile_size

        screen_w, screen_h = self.screen.get_size()
        offset_x = (screen_w - board_width) // 2
        offset_y = (screen_h - board_height) // 2

        self.draw_board(board, offset_x, offset_y)
        pygame.display.flip()
        self.clock.tick(60)

    def draw_board(self, board, ox, oy):
        for i, row in enumerate(board):
            for j, cell in enumerate(row):
                x = ox + j * self.tile_size
                y = oy + i * self.tile_size

                # Draw tile
                pygame.draw.rect(self.screen, (240, 240, 240), (x, y, self.tile_size, self.tile_size))

                # Draw content
                self.draw_piece(cell, x, y)

    def draw_piece(self, cell, x, y):
        cx = x + self.tile_size // 2
        cy = y + self.tile_size // 2

        if cell == "blue":
            pygame.draw.circle(self.screen, (0, 0, 200), (cx, cy), 40)

        elif cell == "red":
            pygame.draw.circle(self.screen, (220, 0, 0), (cx, cy), 40)
        else:
            pygame.draw.rect(self.screen, (255, 165, 0), (x, y, self.tile_size, self.tile_size))
