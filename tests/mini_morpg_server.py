from pygame.locals import *
import pygame
from functions import *

pygame.init()

full_map = []
width, height = 800, 800
scale = 20
coordinates = [0, 0]
temps = 0

map = MapGen(width, height, width/4)

window = pygame.display.set_mode((width, height))

player = pygame.Rect((width/2, height/2), (20, 20))
map_list = Visualize(width, height, map, scale, player, window, coordinates)
Visualize(width, height, map, scale, player, window, coordinates)
pygame.key.set_repeat(True, 200)
hero = pygame.image.load("game/textures/hero.png").convert_alpha()
hero.set_colorkey(None)
window.blit(hero, (width/2, height/2))

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
        if event.type == KEYDOWN:
            if event.key == K_z:
                coordinates[1] -= 1
            elif event.key == K_q:
                coordinates[0] -= 1
            elif event.key == K_d:
                coordinates[0] += 1
            elif event.key == K_s:
                coordinates[1] += 1

        Visualize(width, height, map, scale, player, window, coordinates)

    window.blit(hero, (width/2, height/2))
    pygame.display.flip()
