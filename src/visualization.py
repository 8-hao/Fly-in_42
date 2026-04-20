import pygame
import time


class Visualizer:
    X = 1000
    Y = 600
    title = "Fly-in demo"
    background = (164, 125, 171)
    colors = [(139, 0, 0), (0, 0, 128), (144, 238, 144), (255, 234, 0)]

    def __init__(self):
        self.running = True
        self.screen = pygame.display.set_mode((Visualizer.X, Visualizer.Y))

    def run(self):
        i = 0
        rect = pygame.Rect(5, 5, 20, 15)
        print(f'x={rect.x}, y={rect.y}, w={rect.w}, h={rect.h}')
        print(f'left={rect.left}, top={rect.top}, right={rect.right}, bottom={rect.bottom}')
        print(f'center={rect.center}')
        pygame.display.set_caption(Visualizer.title)
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            self.screen.fill(Visualizer.colors[i])
            while i < 4:
                i+=1
            pygame.draw.rect(self.screen,(0,0,255),rect)
            pygame.display.flip()
            
        
visualization = Visualizer()
visualization.run()