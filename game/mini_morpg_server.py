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
GUI_coords =(150, 750)
font = pygame.font.Font('freesansbold.ttf', 26)
text = ('x :' + str(coordinates[0]) + ' y :' + str(coordinates[1]))
coords_rendered = font.render(text, True, (255,255,255))
enemy_list = []
loop = True

map = MapGen(width, height, details_level)

window = pygame.display.set_mode((width, height))
pygame.display.set_caption('The Princess in The Garage')

player = pygame.Rect((width/2, height/2), (20, 20))
Visualize(width, height, map, scale, window, coordinates, village)
pygame.key.set_repeat(True, 200)
hero = pygame.image.load("game/textures/hero.png").convert_alpha()
hero = pygame.transform.scale(hero, (40, 40))
window.blit(hero, (width/2, height/2))
items = ["game/textures/sword.png"]
selected_item = 0
compteur_enemy = 0
killed = False
end = False

enemy_list.append(Enemy(50, 50))

while loop:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
        if event.type == KEYDOWN:
            if event.key == K_z and coordinates[1] >= 0 and coordinates[0]  >= 0:
                coordinates[1] -= 1
                MoveEnemy(enemy_list, 0, 1, scale)
            elif event.key == K_q and coordinates[1] >= 0 and coordinates[0]  >= 0:
                coordinates[0] -= 1
                MoveEnemy(enemy_list, 1, 0, scale)
            elif event.key == K_d and coordinates[1] >= 0 and coordinates[0]  >= 0:
                coordinates[0] += 1
                MoveEnemy(enemy_list, -1, 0, scale)
            elif event.key == K_s and coordinates[1] >= 0 and coordinates[0]  >= 0:
                coordinates[1] += 1
                MoveEnemy(enemy_list, 0, -1, scale)
            elif event.key == 178:
                selected_item = 0
            elif event.key == 49:
                selected_item = 1
            elif event.key == 50:
                selected_item = 2
            elif event.key == 51:
                selected_item = 3
            elif event.key == 52:
                selected_item = 4
            elif event.key == 53:
                selected_item = 5
            elif event.key == 54:
                selected_item = 6
            elif event.key == 55:
                selected_item = 7
            elif event.key == 56:
                selected_item = 8
            elif event.key == 57:
                selected_item = 9
            elif event.key == 48:
                selected_item = 10
            elif event.key == 41:
                selected_item = 11
            elif event.key == 45:
                selected_item = 12
            elif event.key == 94:
                selected_item = 13
            elif event.key == 36:
                selected_item = 14
            elif event.key == K_e:
                try:
                    items[selected_item]
                    enemy_list, killed = Damage(items, selected_item, enemy_list, width, height, window)
                except:
                    pass     

    visu_temp = Visualize(width, height, map, scale, window, coordinates, village)
    if visu_temp != None:
        village.append(visu_temp)
    window.blit(hero, (width/2, height/2))
    text = ('x :' + str(coordinates[0]) + ' y :' + str(coordinates[1]))
    for i in enemy_list:
        i.draw(window)
        if compteur_enemy == 0:
            i.pursuit(width/2, height/2)
            compteur_enemy = 0
        else:
            compteur_enemy += 1
        if i.Gver(width/2, height/2) == False:
            loop = False
    DrawGui(window, GUI_coords, items, selected_item)
    if killed == True:
        killed = False
        font2 = pygame.font.Font('freesansbold.ttf', 100)
        text = "sword"
        sword = font2.render(text, True, (255,255,255))
        window.blit(sword, (300,400))
    cave = pygame.image.load('game/textures/cave.png').convert()
    cave = pygame.transform.scale(cave, (40, 40))
    window.blit(cave, (1200-coordinates[0]*20, 1200-coordinates[1]*20))
    coords_rendered = font.render(text, True, (255,255,255))
    window.blit(coords_rendered, (0,0))
    pygame.display.flip()

    if abs(1200-coordinates[0]*20 ) <= 400 and abs(1200-coordinates[1]*20) <= 400:
        enemy_list = []
        coords_hero = [400, 700]
        x = 10
        for i in range(0, 5):
            enemy_list.append(Enemy(x, 300))
            x += 30
        while loop:
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                if event.type == KEYDOWN:
                    if event.key == K_z:  #and coords_hero[1] >= 20 and coords_hero[0]  >= 20 and coords_hero[1] <= 720 and coords_hero[0]  <= 720
                        coords_hero[1] -= 20
                    elif event.key == K_q:
                        coords_hero[0] -= 20
                    elif event.key == K_d:
                        coords_hero[0] += 20
                    elif event.key == K_s:
                        coords_hero[1] += 20
                    elif event.key == 178:
                        selected_item = 0
                    elif event.key == 49:
                        selected_item = 1
                    elif event.key == 50:
                        selected_item = 2
                    elif event.key == 51:
                        selected_item = 3
                    elif event.key == 52:
                        selected_item = 4
                    elif event.key == 53:
                        selected_item = 5
                    elif event.key == 54:
                        selected_item = 6
                    elif event.key == 55:
                        selected_item = 7
                    elif event.key == 56:
                        selected_item = 8
                    elif event.key == 57:
                        selected_item = 9
                    elif event.key == 48:
                        selected_item = 10
                    elif event.key == 41:
                        selected_item = 11
                    elif event.key == 45:
                        selected_item = 12
                    elif event.key == 94:
                        selected_item = 13
                    elif event.key == 36:
                        selected_item = 14
                    elif event.key == K_e:
                        try:
                            items[selected_item]
                            enemy_list, killed = DamageCave(items, selected_item, enemy_list, coords_hero, window)
                        except:
                            pass   
            
            pygame.draw.rect(window, (200,200,200), (0, 0, 800, 800), 20)
            pygame.draw.rect(window, (220,220,220), (20, 20, 760, 760))
            window.blit(hero, (coords_hero[0], coords_hero[1]))
            toto = 0
            for i in enemy_list:
                i.draw(window)
                if compteur_enemy == 3:
                    i.pursuit(coords_hero[0]+toto, coords_hero[1])
                    compteur_enemy = 0
                    toto += 20
                else:
                    compteur_enemy += 1
                if i.Gver(coords_hero[0], coords_hero[1]) == False:
                    loop = False
            DrawGui(window, GUI_coords, items, selected_item)
            pygame.display.flip()

            if len(enemy_list) == 0:
                end = True
                loop = False

while end == False:
    for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
    window.fill((0,0,0))
    font3 = pygame.font.Font('freesansbold.ttf', 70)
    text = ("It's the end...")
    text2 = ("You've been morbed.")
    death= font3.render(text, True, (255,255,255))
    death1 = font3.render(text2, True, (255,255,255))
    text_rect = death.get_rect(center=(width/2-20, height/2-20))
    window.blit(death, text_rect)
    window.blit(death1, (text_rect[0]-120, text_rect[1]+100))
    pygame.display.flip()

while True:
    for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
    window.fill((0,0,0))
    font3 = pygame.font.Font('freesansbold.ttf', 50)
    text = ("You've done it !")
    text2 = ("You've not been morbed !")
    death= font3.render(text, True, (255,255,255))
    death1 = font3.render(text2, True, (255,255,255))
    text_rect = death.get_rect(center=(width/2-20, height/2-20))
    window.blit(death, text_rect)
    window.blit(death1, (text_rect[0]-120, text_rect[1]+100))
    princess = pygame.image.load('game/textures/princess.png').convert_alpha()
    princess = pygame.transform.scale(princess, (100, 100))
    window.blit(princess, (text_rect[0]+110, text_rect[1]-100))
    pygame.display.flip()