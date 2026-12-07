
import pygame

pygame.init()

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 850

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()

BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

ALIEN_WIDTH = 70
ALIEN_HEIGHT = 60

def reset_game():
    global invaders, direction

    invaders = []

    for row in range(3):
        for column in range(8):
            alien = {
                "x": 80 + column * 110,
                "y": 60 + row * 75,
                "type": row
            }

            invaders.append(alien)

    direction = 1


reset_game()

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move aliens
    speed = 1
    hit_edge = False

    for alien in invaders:
        new_x = alien["x"] + direction * speed

        if (
            new_x < 10
            or new_x + ALIEN_WIDTH > SCREEN_WIDTH - 10
        ):
            hit_edge = True

    if hit_edge:
        direction *= -1

        for alien in invaders:
            alien["y"] += 20

    else:
        for alien in invaders:
            alien["x"] += direction * speed

    # Draw everything
    screen.fill(BLACK)

    for alien in invaders:
        pygame.draw.rect(
            screen,
            GREEN,
            (alien["x"], alien["y"], ALIEN_WIDTH, ALIEN_HEIGHT)
        )

    pygame.display.update()

pygame.quit()
