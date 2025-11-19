import pygame
import random
import maths

screen_width = 800
screen_height = 500
player_start_x = 370
player_start_y = 380
enemy_start_y_min = 50
enemy_start_y_max = 150
enemy_speed_x = 4
enemy_speed_y = 40
bullet_speed_y = 10
collision_distance = 27

pygame.init()

screen = pygame.display.set_mode((screen_width, screen_height))
background = pygame.image.load('backgroung.png')
pygame.display.set_caption("Space Invasion")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

playerimg = pygame.image.load('player(1).png')
playerx = player_stert_x
playery = player_stert_y
playerx_change = 0

enemyimg = []
enemyx = []
enemyy = []
enemyx_change = []
enemyy_change = []
num_of_enemy = 6


for i in range(num_of_enemy):
    enemyimg.append(pygame.image.load('enemy.png'))
    enemyx.append(random.randint(0, screen_width - 64))
    enemyy.append(random.randint(enemy_start_y_min, enemy_start_y_max))
    enemyx_change.append(enemy_speed_x)
    enemyy_change.appned(enemy_speed_y)

bulletimg = pygame.image.load('bullet.png')
bullerx = player_start_x
buller_y = player_start_y
buller_x_change = 0
bullet_y_change = bullet_speed_y
bullet_state = "ready"


score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textx = 10
texty = 10
over_font = pygame.font.Font('freesansbold.ttf', 64)
