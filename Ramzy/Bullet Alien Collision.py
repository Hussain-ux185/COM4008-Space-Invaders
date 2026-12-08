import pygame

pygame.init()

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 850
PLAYER_SPEED = 7
MAX_PLAYER_BULLETS = 5
FIRE_DELAY = 250
ALIEN_WIDTH = 80
ALIEN_HEIGHT = 70

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Bullet Alien Collision")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)

player = pygame.Rect(475, 800, 50, 20)
player_bullets = []
last_player_shot = 0
score = 0

# Simple stand-in aliens (plain green boxes) in a 3 x 8 grid.
# Each alien is a dictionary, the same shape the real alien system uses.
invaders = []
for row in range(3):
    for column in range(8):
        invaders.append({"x": 80 + column * 110, "y": 60 + row * 75, "type": row})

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
        and len(player_bullets) < MAX_PLAYER_BULLETS
        and current_time - last_player_shot > FIRE_DELAY
    ):
        player_bullets.append(
            pygame.Rect(player.centerx - 2, player.top - 12, 5, 12)
        )
        last_player_shot = current_time

    # Move each bullet, then check whether it hit an alien
    for bullet in player_bullets[:]:
        bullet.y -= 9

        if bullet.bottom < 0:
            player_bullets.remove(bullet)
            continue

        for alien in invaders:
            alien_rect = pygame.Rect(alien["x"], alien["y"], ALIEN_WIDTH, ALIEN_HEIGHT)

            if bullet.colliderect(alien_rect):
                invaders.remove(alien)
                player_bullets.remove(bullet)
                score += 10
                break  # this bullet is gone, so stop checking aliens

    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, player)
    for bullet in player_bullets:
        pygame.draw.rect(screen, YELLOW, bullet)
    for alien in invaders:
        pygame.draw.rect(screen, GREEN, (alien["x"], alien["y"], ALIEN_WIDTH, ALIEN_HEIGHT))
    screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
    pygame.display.update()

pygame.quit()
