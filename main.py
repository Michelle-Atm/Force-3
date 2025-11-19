# TODO: Initialiser le modele, la vue et le controlleur
import pygame
from view.view import GameView

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 600))
clock = pygame.time.Clock()
dt = 0.0

view = GameView(screen)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    view.draw(dt)
    pygame.display.flip()
    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate independent physics
    dt = clock.tick(60) / 1000

pygame.quit()