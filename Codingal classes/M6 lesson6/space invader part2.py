import pygame
pygame.init()
screen = pygame.display.set_mode((600, 400))
background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (600, 400))
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.play(-1)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.blit(background, (0, 0))
    pygame.display.update()

pygame.quit()
