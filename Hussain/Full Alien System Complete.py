# Player 1: Alien System

import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Space Invaders")

clock = pygame.time.Clock()

# Load the three alien sprites

alien_images = [
    pygame.image.load("alien1.png").convert_alpha(),
    pygame.image.load("alien2.png").convert_alpha(),
    pygame.image.load("alien3.png").convert_alpha()
]

alien_images = [
    pygame.transform.scale(image, (70, 60))
    for image in alien_images
]


# Setup, inside reset_game():

def reset_game():

    global invaders, direction, enemy_bullets
    global last_enemy_shot, next_enemy_shot

    invaders = []

    for row in range(3):
        for column in range(8):
            alien = {
                "x": 80 + column * 85,
                "y": 100 + row * 75,
                "type": row
            }

            invaders.append(alien)

    direction = 1

    enemy_bullets = []

    last_enemy_shot = pygame.time.get_ticks()

    next_enemy_shot = random.randint(500, 1500)


# Start game

reset_game()

running = True

while running:

    clock.tick(60)

    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))


    # Speed increases as invaders are destroyed:

    speed = 1 + (24 - len(invaders)) * 0.12


    # Side-to-side movement and dropping down at the edges:

    hit_edge = False

    for alien in invaders:
        new_x = alien["x"] + direction * speed

        if new_x < 10 or new_x + 70 > 790:
            hit_edge = True

    if hit_edge:
        direction *= -1

        for alien in invaders:
            alien["y"] += 20

    else:
        for alien in invaders:
            alien["x"] += direction * speed


    # Random firing at the player:

    if invaders and current_time - last_enemy_shot > next_enemy_shot:

        alien = random.choice(invaders)

        enemy_bullets.append(
            pygame.Rect(alien["x"] + 32, alien["y"] + 60, 5, 12)
        )

        last_enemy_shot = current_time

        next_enemy_shot = random.randint(500, 1500)


    # Drawing the three alien types:

    for alien in invaders:
        screen.blit(
            alien_images[alien["type"]],
            (alien["x"], alien["y"])
        )


    # Draw enemy bullets:

    for bullet in enemy_bullets:
        pygame.draw.rect(screen, (255, 255, 255), bullet)


    # Move enemy bullets:

    for bullet in enemy_bullets:
        bullet.y += 5

    enemy_bullets = [
        bullet for bullet in enemy_bullets
        if bullet.y < 800
    ]


    pygame.display.update()

pygame.quit()
