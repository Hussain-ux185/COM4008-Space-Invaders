import pygame

pygame.init()

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 850
PLAYER_SPEED = 7
MAX_PLAYER_BULLETS = 5   # most bullets on screen at once
FIRE_DELAY = 250         # milliseconds between shots

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Player Shooting")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)

player = pygame.Rect(475, 800, 50, 20)
player_bullets = []
last_player_shot = 0

running = True

while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()  # milliseconds since the game started

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        player.x += PLAYER_SPEED

    player.clamp_ip(screen.get_rect())

    # Shoot: only if SPACE is held, there are fewer than 5 bullets,
    # and enough time has passed since the last shot
    if (
        keys[pygame.K_SPACE]
        and len(player_bullets) < MAX_PLAYER_BULLETS
        and current_time - last_player_shot > FIRE_DELAY
    ):
        player_bullets.append(
            pygame.Rect(player.centerx - 2, player.top - 12, 5, 12)
        )
        last_player_shot = current_time

    # Move bullets up, and remove any that leave the top of the screen
    for bullet in player_bullets[:]:
        bullet.y -= 9
        if bullet.bottom < 0:
            player_bullets.remove(bullet)

    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, player)
    for bullet in player_bullets:
        pygame.draw.rect(screen, YELLOW, bullet)
    pygame.display.update()

pygame.quit()
