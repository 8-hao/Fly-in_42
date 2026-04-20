import pygame

import time


class Visualizer:
    X = 1000
    Y = 600
    title = "Fly-in demo"
    background = (164, 125, 171)
    def __init__(self):
        self.running = True
        self.screen = pygame.display.set_mode((Visualizer.X, Visualizer.Y))

    def run(self):
        self.screen.fill(Visualizer.background)
        rect = pygame.Rect(0, 0, 20, 15)
        pygame.display.update(self.screen,(0,0,255), rect)
        dir(rect)
        pygame.display.update()
        pygame.display.set_caption()
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
        
visualization = Visualizer()
visualization.run()