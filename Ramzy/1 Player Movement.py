import pygame

pygame.init()

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 850
PLAYER_SPEED = 7

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Player Movement")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# The player is a rectangle: x, y, width, height
player = pygame.Rect(475, 800, 50, 20)

running = True

while running:
    clock.tick(60)  # 60 frames per second

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= PLAYER_SPEED

    if keys[pygame.K_RIGHT]:
        player.x += PLAYER_SPEED

    # Stop the player leaving the screen
    player.clamp_ip(screen.get_rect())

    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, player)
    pygame.display.update()

pygame.quit()
