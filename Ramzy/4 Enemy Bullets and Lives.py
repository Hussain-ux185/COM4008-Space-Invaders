import pygame
import random

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PLAYER_SPEED = 7
START_LIVES = 3
MAX_PLAYER_BULLETS = 5
FIRE_DELAY = 250
ALIEN_WIDTH = 80
ALIEN_HEIGHT = 70

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Enemy Bullets and Lives")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 80)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

player = pygame.Rect(375, 550, 50, 20)
player_bullets = []
enemy_bullets = []
last_player_shot = 0
score = 0
lives = START_LIVES
game_over = False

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

    # Everything in this block only runs while the game is still going
    if not game_over:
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

        # Random alien picks a moment to fire at the player
        if invaders and current_time - last_enemy_shot > next_enemy_shot:
            alien = random.choice(invaders)
            enemy_bullets.append(
                pygame.Rect(alien["x"] + ALIEN_WIDTH // 2 - 2,
                            alien["y"] + ALIEN_HEIGHT, 5, 12)
            )
            last_enemy_shot = current_time
            next_enemy_shot = random.randint(500, 1500)

        # Enemy bullets: move down, hit the player
        for bullet in enemy_bullets[:]:
            bullet.y += 6

            if bullet.top > SCREEN_HEIGHT:
                enemy_bullets.remove(bullet)

            elif bullet.colliderect(player):
                lives -= 1

                # Respawn the player in the middle
                player.x = 375
                player.y = 550

                enemy_bullets.clear()
                break

        # Player bullets: move up, hit aliens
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
                    break

        # No lives left means the game is over
        if lives <= 0:
            game_over = True

    # Drawing
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, player)
    for bullet in player_bullets:
        pygame.draw.rect(screen, YELLOW, bullet)
    for bullet in enemy_bullets:
        pygame.draw.rect(screen, WHITE, bullet)
    for alien in invaders:
        pygame.draw.rect(screen, GREEN, (alien["x"], alien["y"], ALIEN_WIDTH, ALIEN_HEIGHT))

    screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
    screen.blit(font.render(f"Lives: {lives}", True, WHITE), (SCREEN_WIDTH - 110, 10))

    if game_over:
        image = big_font.render("GAME OVER", True, RED)
        screen.blit(image, image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)))

    pygame.display.update()

pygame.quit()
