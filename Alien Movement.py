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

speed = 1

hit_edge = False

for alien in invaders:
    new_x = alien["x"] + direction * speed

    if new_x < 10 or new_x > 750:
        hit_edge = True

if hit_edge:
    direction *= -1

    for alien in invaders:
        alien["y"] += 20
else:
    for alien in invaders:
        alien["x"] += direction * speed