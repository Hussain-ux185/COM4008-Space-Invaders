import pygame
import random

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PLAYER_SPEED = 7
MAX_PLAYER_BULLETS = 5
FIRE_DELAY = 250
ALIEN_WIDTH = 80
ALIEN_HEIGHT = 70

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Enemy Bullets and Lives")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)

player = pygame.Rect(375, 550, 50, 20)
player_bullets = []
enemy_bullets = []
last_player_shot = 0
score = 0

# Enemy shooting timer (same idea as the alien system)
last_enemy_shot = pygame.time.get_ticks()
next_enemy_shot = random.randint(500, 1500)

# Stand-in aliens that stay still (the alien system will make them move)
invaders = []
for row in range(3):
    for column in range(8):
        invaders.append({"x": 40 + column * 85, "y": 40 + row * 75})

running = True

while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        player.x += PLAYER_SPEED
    player.clamp_ip(screen.get_rect())

    if (
        keys[pygame.K_SPACE]
        and len(player_bullets)
