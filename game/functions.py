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
        
        for i in map[int(coordinates[1]):int(height/scale)+int(coordinates[1])+scale*2]:
            x = 0
            for j in i[int(coordinates[0]):int(width/scale)+int(coordinates[0])+scale*2]:
                rect = Rect(x*scale, y*scale, 1*scale, 1*scale)
                if j < -0.29:
                    pygame.draw.rect(window, (54, 73, 195), (rect.left, rect.top, rect.width, rect.height))
                    x += 1
                elif j < -0.285:
                    pygame.draw.rect(window, (255,255,0), (rect.left, rect.top, rect.width, rect.height))
                    x += 1
                elif j < 0.1:
                    pygame.draw.rect(window, (6, 154, 6), (rect.left, rect.top, rect.width, rect.height))
                    if (j > 0.06 and j < 0.07) or (j > 0.02 and j < 0.03) or (j < -0.02 and j > -0.03) or(j < -0.06 and j > -0.07) or (j < -0.1 and j > -0.11) or (j < -0.14 and j > -0.15) or (j < -0.18 and j > -0.19) or (j < -0.22 and j > -0.23) or (j < -0.26 and j > -0.27):
                        window.blit(grass2, (20*x, 20*y))

                    # Génération des villages

                    elif j < -0.0311 and j > -0.0312 and village_spawn == False:
                        if len(village_already) == 0:
                            village_temp.append((x,y))
                            village_spawn, coords = True, (x, y)
                            local = True
                        else:
                            for z in village_already:
                                if abs(z[0][0] - x) >= 100 and  abs(z[0][1] - y >= 100):
                                    village_temp.append(x,y)
                                    village_spawn, coords = True, (x, y)
                                    local = True
                                else:
                                    village_spawn, coords = True, (z[0][0], z[0][1])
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

    if village_spawn == True:
        window.blit(village, (width/2-(coordinates[0]-coords[0])*scale, height/2-(coordinates[1]-coords[1])*scale))
        if local == True:
            return village_temp
        else:
            return
    else:
        return

def DrawGui(window, coords, items, selected):
    inventory = pygame.image.load('game/textures/inventory.png').convert()
    inventory_choice = pygame.image.load('game/textures/inventory_choice.png').convert_alpha()
    inventory_choice = pygame.transform.scale(inventory_choice, (32, 32))
    window.blit(inventory, coords)
    if len(items) != 0:
        x = 12
        for i in items:
            item = pygame.image.load(i).convert_alpha()
            item = pygame.transform.scale(item, (28, 28))
            window.blit(item, (coords[0]+x, 756))
            x += 32
        x = 12
    window.blit(inventory_choice, (coords[0]+x-2+32*selected, 754))

class Enemy:

    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def draw(self, window):
        sus = pygame.image.load('game/textures/sus.png').convert_alpha()
        sus = pygame.transform.scale(sus, (25, 25))
        window.blit(sus, (self.x, self.y))

    def pursuit(self, x, y):
        if self.x > x:
            self.x -= 1
        if self.x < x:
            self.x += 1
        if self.y > y:
            self.y -= 1
        if self.y < y:
            self.y += 1

    def Gver(self, x, y):
        if self.x == x and self.y == y:
            return False
        else:
            return True

    def Position(self):
        return (self.x, self.y)

    def SetNewPos(self, x, y):
        self.x += x
        self.y += y

def Damage(items, selected, enemy_list, width, height, window):
    list = enemy_list
    killed = False
    if items[selected] == 'game/textures/sword.png':
        for enemy in list:
            print(list)
            if abs(enemy.Position()[0]-width/2) < 10 or abs(enemy.Position()[1]-height/2) < 10:
                killed = True
                list.remove(enemy)
                print(list)
    
    return list, killed

def DamageCave(items, selected, enemy_list, coords, window):
    list = enemy_list
    killed = False
    if items[selected] == 'game/textures/sword.png':
        for enemy in list:
            print(list)
            if abs(enemy.Position()[0]-coords[0]) < 10 or abs(enemy.Position()[1]-coords[1]) < 10:
                killed = True
                list.remove(enemy)
                print(list)
    
    return list, killed

def MoveEnemy(enemy_list, x, y, scale):
    for i in enemy_list:
        i.SetNewPos(x*scale, y*scale)