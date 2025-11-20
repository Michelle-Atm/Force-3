import pygame
from view.menu import Menu

class GameView:
    def __init__(self, screen, model):
        self.screen = screen

        self.tile_size = 120
        self.clock = pygame.time.Clock()

        self.model = model
        self.menu = Menu(screen)

    def draw(self):
        """
        Draw the whole screen with its content
        """
        pygame.display.set_caption("Force 3")

        self.screen.fill((30, 30, 30))

        board = self.model.board.grid

        rows, cols = len(board), len(board[0])

        board_width = cols * self.tile_size
        board_height = rows * self.tile_size

        screen_w, screen_h = self.screen.get_size()
        offset_x = (screen_w - board_width) // 2
        offset_y = (screen_h - board_height) // 2

        # self.menu.draw_main_menu()
        # self.menu.draw_second_menu()
        self.menu.draw_third_menu()

        # self.draw_board(board, offset_x, offset_y)
        pygame.display.flip()
        self.clock.tick(60)

    def draw_board(self, board, ox: int, oy: int):
        """
        Draw the board
        :param board:
        :param ox:
        :param oy:
        """
        for i, row in enumerate(board):
            for j, cell in enumerate(row):
                x = ox + j * self.tile_size
                y = oy + i * self.tile_size

                # Draw tile
                pygame.draw.rect(self.screen, (240, 240, 240), (x, y, self.tile_size, self.tile_size))



                # Draw content
                self.draw_piece(cell, x, y)

    def draw_piece(self, cell: str, x: int, y: int):
        """
        Draw a piece
        :param cell:
        :param x:
        :param y:
        """
        cx = x + self.tile_size // 2
        cy = y + self.tile_size // 2

        if cell == "black":
            pygame.draw.circle(self.screen, (0, 0, 200), (cx, cy), 40)

        elif cell == "white":
            pygame.draw.circle(self.screen, (220, 0, 0), (cx, cy), 40)
        elif cell == "empty":
            pygame.draw.rect(self.screen, (255, 165, 0), (x, y, self.tile_size, self.tile_size))

        # Border of each cell
        pygame.draw.rect(self.screen, (220, 220, 220), (x, y, self.tile_size, self.tile_size), width=1)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # Left click
            mouse_pos = pygame.mouse.get_pos()

            for text, rect in self.buttons:
                if rect.collidepoint(mouse_pos):
                    return text  # Return the selected option

        return None
