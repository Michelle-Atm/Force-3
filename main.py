# TODO: Build the Controller, Model and View
import pygame
from view.view import GameView
from model.model import GameModel

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 600))

model = GameModel()
view = GameView(screen, model)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    view.draw()

pygame.quit()
