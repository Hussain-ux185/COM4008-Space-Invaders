import pygame

BLOCK_SIZE = 5
DAMAGE_SIZE = 15
BARRIER_Y = 480


# The whole Barrier class:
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
            b for b in self.blocks
            if not b.colliderect(damage)
        ]

        return True

    def draw(self):
        for block in self.blocks:
            pygame.draw.rect(screen, GREEN, block)


# Setup, inside reset_game():
barriers = [
    Barrier(x, BARRIER_Y)
    for x in (96, 272, 448, 624)
]


# Barrier hit checks for both bullet types:

# Player bullet loop
for bullet in player_bullets[:]:
    if any(barrier.hit(bullet) for barrier in barriers):
        player_bullets.remove(bullet)
        continue

    # Keep your existing player bullet collision code here


# Enemy bullet loop
for bullet in enemy_bullets[:]:
    if any(barrier.hit(bullet) for barrier in barriers):
        enemy_bullets.remove(bullet)
        continue

    # Keep your existing enemy bullet collision code here


# Drawing (inside your main game loop):
for barrier in barriers:
    barrier.draw()