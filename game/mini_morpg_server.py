from pygame.locals import *
import pygame
from functions import *

pygame.init()

full_map = []
width, height = 800, 800
scale = 20 #nbr de pixel afficher de la map
coordinates = [0, 0]
details_level = 150
village = []
font = pygame.font.Font('freesansbold.ttf', 32)
text = ('x :' + str(coordinates[0]) + ' y :' + str(coordinates[1]))
coords_rendered = font.render(text, True, (255,255,255))

map = MapGen(width, height, details_level)

window = pygame.display.set_mode((width, height))

player = pygame.Rect((width/2, height/2), (20, 20))
Visualize(width, height, map, scale, window, coordinates, village)
pygame.key.set_repeat(True, 200)
hero = pygame.image.load("game/textures/hero.png").convert_alpha()
hero = pygame.transform.scale(hero, (40, 40))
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
            
            visu_temp = Visualize(width, height, map, scale, window, coordinates, village)
            if visu_temp != None:
                village.append(visu_temp)

    window.blit(hero, (width/2, height/2))
    text = ('x :' + str(coordinates[0]) + ' y :' + str(coordinates[1]))
    coords_rendered = font.render(text, True, (255,255,255))
    window.blit(coords_rendered, (0,0))
    pygame.display.flip()
