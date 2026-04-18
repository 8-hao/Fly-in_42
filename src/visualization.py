import pygame
import time


pygame.init()
pygame.display.set_caption("Fly-in animation")

colors = {"BLACK" : (0, 0, 0),
            "GRAY" : (127, 127, 127),
            "WHITE" : (255, 255, 255),
}

screen = pygame.display.set_mode((1000,900))
for name,color in colors.items():
    screen.fill(color)
    pygame.display.update()
running = True
counter = 0
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        print(event)
pygame.quit()