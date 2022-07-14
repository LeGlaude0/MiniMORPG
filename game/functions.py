import noise
import numpy as np
import pygame
from pygame.locals import *
import random

def MapGen(width, height, scale):
    full_map = np.zeros((width, height))
    for i in range(height):
        for j in range(width):
            full_map[i, j] = noise.pnoise2(i/scale, j/scale, octaves=6, persistence=0.5, lacunarity=2.0, base=0)

    return full_map

def Visualize(width, height, map, scale, player, window, coordinates):

    y = 0
    if coordinates[1] >= 0 and coordinates[0]  >= 0:
        for i in map[int(coordinates[1]):int(height/scale)+int(coordinates[1])]:
            x = 0
            for j in i[int(coordinates[0]):int(width/scale)+int(coordinates[0])]:
                rect = Rect(x*scale, y*scale, 1*scale, 1*scale)
                if j < -0.29:
                    pygame.draw.rect(window, (54, 73, 195), (rect.left, rect.top, rect.width, rect.height))
                    x += 1
                elif j < -0.285:
                    pygame.draw.rect(window, (255,255,0), (rect.left, rect.top, rect.width, rect.height))
                    x += 1
                elif j < 0.1:
                    pygame.draw.rect(window, (6, 154, 6), (rect.left, rect.top, rect.width, rect.height))
                    if random.randrange(0, 20) == 15:
                        grass2 = pygame.image.load('MiniMORPG-main/game/textures/grass2.png')
                        window.blit(grass2, (20*x, 20*y))
                    #grass = pygame.image.load("MiniMORPG-main/game/textures/grass.png").convert_alpha()
                    #window.blit(grass, (20*x, 20*y))
                    x += 1
                elif j < 0.3:
                    pygame.draw.rect(window, (0, 128, 0), (rect.left, rect.top, rect.width, rect.height))
                    x += 1
                elif j < 0.36:
                    pygame.draw.rect(window, (128, 128, 128), (rect.left, rect.top, rect.width, rect.height))
                    x += 1
                elif j < 0.5:
                    pygame.draw.rect(window, (105, 105, 105), (rect.left, rect.top, rect.width, rect.height))
                    x += 1

            y += 1
    else:
        print("Tu ne peux pas aller par là pour le moment...")
