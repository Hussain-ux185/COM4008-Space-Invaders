
import pygame
import random

pygame.init()

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 850

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)

ALIEN_WIDTH = 70
ALIEN_HEIGHT = 60
PLAYER_SPEED = 7
MAX_PLAYER_BULLETS = 5
FIRE_DELAY = 250

font = pygame.font.Font(None, 36)

# Load alien sprites
alien_images = [
    pygame.image.load("alien1.png").convert_alpha(),
    pygame.image.load("alien2.png").convert_alpha(),
    pygame.image.load("alien3.png").convert_alpha()
]

# Resize alien sprites
alien_images = [
    pygame.transform.scale(image, (ALIEN_WIDTH, ALIEN_HEIGHT))
    for image in alien_images
]


def reset_game():
    global invaders, direction
    global enemy_bullets, player_bullets
    global last_enemy_shot, next_enemy_shot, last_player_shot
    global player, score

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
    enemy_bullets = []
    player_bullets = []

    player = pygame.Rect(475, 800, 50, 20)
    score = 0

    last_enemy_shot = pygame.time.get_ticks()
    next_enemy_shot = random.randint(500, 1500)
    last_player_shot = 0


reset_game()

running = True

while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Move player
    if keys[pygame.K_LEFT]:
        player.x -= PLAYER_SPEED

    if keys[pygame.K_RIGHT]:
        player.x += PLAYER_SPEED

    player.clamp_ip(screen.get_rect())

    # Player shooting
    if (
        keys[pygame.K_SPACE]
        and len(player_bullets) < MAX_PLAYER_BULLETS
        and current_time - last_player_shot > FIRE_DELAY
    ):
        player_bullets.append(
            pygame.Rect(player.centerx - 2, player.top - 12, 5, 12)
        )

        last_player_shot = current_time

    # Increase speed as aliens are destroyed
    speed = 1 + (24 - len(invaders)) * 0.12

    # Move aliens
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

    # Random enemy shooting
    if invaders and current_time - last_enemy_shot > next_enemy_shot:
        alien = random.choice(invaders)

        enemy_bullets.append(
            pygame.Rect(
                alien["x"] + ALIEN_WIDTH // 2 - 2,
                alien["y"] + ALIEN_HEIGHT,
                5,
                12
            )
        )

        last_enemy_shot = current_time
        next_enemy_shot = random.randint(500, 1500)

    # Move player bullets and check collisions
    for bullet in player_bullets[:]:
        bullet.y -= 9

        if bullet.bottom < 0:
            player_bullets.remove(bullet)
            continue

        for alien in invaders:
            alien_rect = pygame.Rect(
                alien["x"],
                alien["y"],
                ALIEN_WIDTH,
                ALIEN_HEIGHT
            )

            if bullet.colliderect(alien_rect):
                invaders.remove(alien)
                player_bullets.remove(bullet)
                score += 10
                break

    # Move enemy bullets
    for bullet in enemy_bullets[:]:
        bullet.y += 6

        if bullet.top > SCREEN_HEIGHT:
            enemy_bullets.remove(bullet)

    # Draw everything
    screen.fill(BLACK)

    # Draw the correct sprite for each alien type
    for alien in invaders:
        screen.blit(
            alien_images[alien["type"]],
            (alien["x"], alien["y"])
        )

    for bullet in enemy_bullets:
        pygame.draw.rect(screen, WHITE, bullet)

    for bullet in player_bullets:
        pygame.draw.rect(screen, YELLOW, bullet)

    pygame.draw.rect(screen, WHITE, player)

    screen.blit(
        font.render(f"Score: {score}", True, WHITE),
        (10, 10)
    )

    pygame.display.update()

pygame.quit()
