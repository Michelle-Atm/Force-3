import pygame
from view.view import GameView
from model.model import GameModel
from controller.controller import GameController

def main():
    pygame.init()
    # Fenêtre redimensionnable
    screen = pygame.display.set_mode((1080, 600), pygame.RESIZABLE)
    pygame.display.set_caption("Force 3 - MVC")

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

if __name__ == "__main__":
    main()