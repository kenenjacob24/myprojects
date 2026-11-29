import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Space Invader")

# Create player
player = pygame.Rect(280, 330, 40, 40)

# Create 7 enemies
enemies = []

for i in range(7):
    x = random.randint(0, 560)
    y = random.randint(0, 250)
    enemy = pygame.Rect(x, y, 40, 40)
    enemies.append(enemy)

# Score
score = 0

font = pygame.font.SysFont(None, 30)

running = True

while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move player
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5
    if keys[pygame.K_UP]:
        player.y -= 5
    if keys[pygame.K_DOWN]:
        player.y += 5

# Draw player
pygame.draw.rect(screen, (0, 255, 0), player)

# Draw enemies and check collision
for enemy in enemies:
    pygame.draw.rect(screen, (255, 0, 0), enemy)

    if player.colliderect(enemy):
        score += 1
        enemy.x = random.randint(0, 560)
        enemy.y = random.randint(0, 250)

# Display score
text = font.render("Score: " + str(score), True, (255, 255, 255))
screen.blit(text, (10, 10))

pygame.display.update()

pygame.quit()
