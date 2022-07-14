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

def Visualize(width, height, map, scale, window, coordinates, village_already):

    grass2 = pygame.image.load('game/textures/grass2.png')
    village = pygame.image.load('game/textures/village.png')
    village = pygame.transform.scale(village, (600, 600))
    village_temp = []
    village_spawn = False
    coords = []
    local = False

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
                    if j > 0.05 and j < 0.053:
                        window.blit(grass2, (20*x, 20*y))
                    elif j > 0.02 and j < 0.023:
                        window.blit(grass2, (20*x, 20*y))
                    elif j < -0.02 and j > -0.023:
                        window.blit(grass2, (20*x, 20*y))

                    # Génération des villages

                    elif j < -0.0311 and j > -0.0312 and village_spawn == False:
                        if len(village_already) == 0:
                            village_temp.append((x,y))
                            village_spawn, coords = True, (x, y)
                            print(coords)
                            local = True
                        else:
                            for z in village_already:
                                if abs(z[0][0] - x) >= 100 and  abs(z[0][1] - y >= 100):
                                    village_temp.append(x,y)
                                    village_spawn, coords = True, (x, y)
                                    print(coords)
                                    local = True
                                else:
                                    village_spawn, coords = True, (z[0][0], z[0][1])
                                    (print(coords))
                    #grass = pygame.image.load("game/textures/grass.png").convert_alpha()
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

    if village_spawn == True:
        print('yo')
        window.blit(village, (width-(coordinates[0]-coords[0])*scale, height-(coordinates[1]-coords[1])*scale))
        print(800-(coordinates[0]-coords[0])*scale, 800-(coordinates[1]-coords[1])*scale-800)
        if local == True:
            return village_temp
        else:
            return
    else:
        return
