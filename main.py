# TODO: Build the Controller, Model and View
import pygame
from view.view import GameView
from model.model import GameModel
from controller.controller import GameController

# Initialize pygame
pygame.init()

# Set the height and width
screen = pygame.display.set_mode((1080, 600))

model = GameModel()
view = GameView(screen, model)
controller = GameController(model, view)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        controller.handle_event(event)

    view.draw()

pygame.quit()
