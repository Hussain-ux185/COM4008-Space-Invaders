invaders = []

for row in range(3):
    for column in range(8):
        alien = {
            "x": 80 + column * 75,
            "y": 100 + row * 50,
            "type": row
        }
        invaders.append(alien)

direction = 1
enemy_bullets = []