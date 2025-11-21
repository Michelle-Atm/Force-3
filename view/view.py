import pygame
from view.menu import Menu


class GameView:
    def __init__(self, screen, model):
        """
        :param screen: pygame display surface
        :param model: model
        """
        self.screen = screen
        self.model = model
        self.menu = Menu(screen)

        self.state = "main_menu"
        self.buttons = []

        self.tile_size = 150
        self.clock = pygame.time.Clock()

        self.background = pygame.image.load("view/images/img.png").convert()
        self.background = pygame.transform.scale(self.background, (self.screen.get_size()[0], self.screen.get_size()[1]))

    def draw(self):
        """
        Draw the whole screen with its content
        """
        pygame.display.set_caption("Force 3")
        self.screen.fill((30, 30, 30))

        if self.state == "main_menu":
            self.buttons = self.menu.draw_main_menu()

        elif self.state == "mode_menu":
            self.buttons = self.menu.draw_mode_menu()

        elif self.state == "color_menu":
            self.buttons = self.menu.draw_color_menu()

        elif self.state == "board":
            self.draw_board()


        pygame.display.flip()
        self.clock.tick(60)

    def draw_board(self):
        """
        Draw the board
        """
        self.screen.blit(self.background, (0, 0))
        board = self.model.board.grid

        rows, cols = len(board), len(board[0])

        board_width = cols * self.tile_size
        board_height = rows * self.tile_size

        screen_w, screen_h = self.screen.get_size()
        offset_x = (screen_w - board_width) // 2
        offset_y = (screen_h - board_height) // 2

        for i, row in enumerate(board):
            for j, cell in enumerate(row):
                x = offset_x + j * self.tile_size
                y = offset_y + i * self.tile_size

                # Draw tile
                pygame.draw.rect(self.screen, (0, 200, 0), (x, y, self.tile_size, self.tile_size))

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
            pygame.draw.circle(self.screen, (0, 0, 0), (cx, cy), 40)

        elif cell == "white":
            pygame.draw.circle(self.screen, (255, 255, 255), (cx, cy), 40)

        elif cell == "empty":
            pygame.draw.rect(self.screen, (255, 255, 255), (x, y, self.tile_size, self.tile_size))

        # Border of each cell
        pygame.draw.rect(self.screen, (255, 255, 255), (x, y, self.tile_size, self.tile_size), width=2)
