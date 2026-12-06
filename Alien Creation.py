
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
    global invaders

    invaders = []

    for row in range(3):
        for column in range(8):
            alien = {
                "x": 80 + column * 110,
                "y": 60 + row * 75,
                "type": row
            }

            invaders.append(alien)


reset_game()

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK)

    for alien in invaders:
        pygame.draw.rect(
            screen,
            GREEN,
            (alien["x"], alien["y"], ALIEN_WIDTH, ALIEN_HEIGHT)
        )

    pygame.display.update()

pygame.quit()
