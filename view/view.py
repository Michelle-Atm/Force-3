import pygame

class GameView:
    def __init__(self, screen, model):
        self.screen = screen
        self.model = model
        self.tile_size = 120

    def draw(self):
        """
        Draw the board view
        """
        clock = pygame.time.Clock()
        self.screen.fill((50, 50, 50))

        board = self.model.board.grid

        for i in range(3):
            for j in range(3):
                x = i * self.tile_size
                y = j * self.tile_size

                if (i%2 == 0) and (j%2 == 0):
                    board[i][j] = "blue"
                else:
                    board[i][j] = "red"

                # draw square tile or empty space
                pygame.draw.rect(self.screen, (255, 255, 255), (x, y, self.tile_size, self.tile_size), 2)

                if board[i][j]:
                    color = (0, 0, 255) if board[i][j] == "blue" else (255, 0, 0)
                    pygame.draw.circle(self.screen, color, (x+60, y+60), 30)

        pygame.display.flip()
        # limits FPS to 60
        clock.tick(60)
