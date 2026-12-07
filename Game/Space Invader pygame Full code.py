import pygame
import random

pygame.init()

# Screen settings
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 850

# Detect laptop screen resolution
display_info = pygame.display.Info()

desktop_width = display_info.current_w
desktop_height = display_info.current_h

# Calculate a suitable window size
scale = min(
    1.0,
    (desktop_width - 80) / SCREEN_WIDTH,
    (desktop_height - 100) / SCREEN_HEIGHT
)

WINDOW_WIDTH = int(SCREEN_WIDTH * scale)
WINDOW_HEIGHT = int(SCREEN_HEIGHT * scale)

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# Create original game surface
game_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))

pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()

font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 80)

# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)

# Player settings
PLAYER_SPEED = 7
START_LIVES = 3
MAX_PLAYER_BULLETS = 5
FIRE_DELAY = 250

# Alien settings
ALIEN_WIDTH = 80
ALIEN_HEIGHT = 70

# Barrier settings
BLOCK_SIZE = 5
DAMAGE_SIZE = 15
BARRIER_Y = 680


class Barrier:
    def __init__(self, x, y):
        self.blocks = []

        for row in range(6):
            for column in range(16):
                block = pygame.Rect(
                    x + column * BLOCK_SIZE,
                    y + row * BLOCK_SIZE,
                    BLOCK_SIZE,
                    BLOCK_SIZE
                )
                self.blocks.append(block)

    def hit(self, bullet):
        index = bullet.collidelist(self.blocks)

        if index == -1:
            return False

        damage = pygame.Rect(0, 0, DAMAGE_SIZE, DAMAGE_SIZE)
        damage.center = self.blocks[index].center

        self.blocks = [
            block for block in self.blocks
            if not block.colliderect(damage)
        ]

        return True

    def draw(self):
        for block in self.blocks:
            pygame.draw.rect(game_surface, GREEN, block)


def reset_game():
    global invaders, direction, enemy_bullets, player_bullets, barriers
    global player, lives, score, game_over, won
    global last_enemy_shot, next_enemy_shot, last_player_shot

    # Create aliens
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

    # Create barriers
    barriers = [
        Barrier(x, BARRIER_Y)
        for x in (100, 320, 600, 820)
    ]

    # Create player
    player = pygame.Rect(475, 800, 50, 20)

    lives = START_LIVES
    score = 0
    game_over = False
    won = False

    last_enemy_shot = pygame.time.get_ticks()
    next_enemy_shot = random.randint(500, 1500)
    last_player_shot = 0


def draw_centred(text, text_font, colour, y):
    image = text_font.render(text, True, colour)
    game_surface.blit(
        image,
        image.get_rect(center=(SCREEN_WIDTH // 2, y))
    )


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


reset_game()

# Main game loop
running = True

while running:

    clock.tick(60)
    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:

        keys = pygame.key.get_pressed()

        # Move player
        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED

        player.clamp_ip(game_surface.get_rect())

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

        # Increase speed as invaders are destroyed
        speed = 1 + (24 - len(invaders)) * 0.12

        # Move invaders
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

        # Enemy shooting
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

        # Move player bullets
        for bullet in player_bullets[:]:
            bullet.y -= 9

            if bullet.bottom < 0:
                player_bullets.remove(bullet)
                continue

            # Hit a barrier?
            if any(barrier.hit(bullet) for barrier in barriers):
                player_bullets.remove(bullet)
                continue

            # Hit an invader?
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

            elif any(barrier.hit(bullet) for barrier in barriers):
                enemy_bullets.remove(bullet)

            elif bullet.colliderect(player):
                lives -= 1

                # Respawn player
                player.x = 475
                player.y = 800

                enemy_bullets.clear()
                break

        # Check for game over or win
        if lives <= 0:
            game_over = True

        elif any(
            alien["y"] + ALIEN_HEIGHT >= BARRIER_Y
            for alien in invaders
        ):
            game_over = True

        elif not invaders:
            game_over = True
            won = True

    # Drawing
    game_surface.fill(BLACK)

    # Draw aliens
    for alien in invaders:
        game_surface.blit(
            alien_images[alien["type"]],
            (alien["x"], alien["y"])
        )

    # Draw enemy bullets
    for bullet in enemy_bullets:
        pygame.draw.rect(game_surface, WHITE, bullet)

    # Draw player bullets
    for bullet in player_bullets:
        pygame.draw.rect(game_surface, YELLOW, bullet)

    # Draw barriers
    for barrier in barriers:
        barrier.draw()

    # Draw player
    pygame.draw.rect(game_surface, WHITE, player)

    # Score and lives
    game_surface.blit(
        font.render(f"Score: {score}", True, WHITE),
        (10, 10)
    )

    game_surface.blit(
        font.render(f"Lives: {lives}", True, WHITE),
        (SCREEN_WIDTH - 110, 10)
    )

    # End screen
    if game_over:
        if won:
            draw_centred("YOU WIN!", big_font, GREEN, SCREEN_HEIGHT // 2)
        else:
            draw_centred("GAME OVER", big_font, RED, SCREEN_HEIGHT // 2)

        draw_centred(
            "Press R to restart",
            font,
            WHITE,
            SCREEN_HEIGHT // 2 + 60
        )

    # Scale game to laptop window
    scaled_surface = pygame.transform.scale(
        game_surface,
        (WINDOW_WIDTH, WINDOW_HEIGHT)
    )

    screen.fill(BLACK)
    screen.blit(scaled_surface, (0, 0))

    pygame.display.update()

pygame.quit()
