# TODO: Build the Controller, Model and View
import pygame
from view.view import GameView
from model.model import GameModel

# Initialize pygame
pygame.init()

# Set the height and width
size = [1080, 600]
screen = pygame.display.set_mode(size)

model = GameModel()
view = GameView(screen, model)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    view.draw()

pygame.quit()
