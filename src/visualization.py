import pygame

RED = (128, 0, 32)
class Visualizer:
    X = 1200
    Y = 800
    RADUIS = 50
    title = "Fly-in demo"
    background = (164, 125, 171)
    colors = [(139, 0, 0), (0, 0, 128), (144, 238, 144), (255, 234, 0)]
    points = [(100, 100), (200, 50), (300, 100), (250, 200), (150, 200)]

    def __init__(self):
        self.running = True
        self.screen = pygame.display.set_mode((Visualizer.X, Visualizer.Y))

    def run(self, zones, startx, endx):
        graph_width = endx - startx
        distance = 180 - graph_width*8
        graphy = Visualizer.Y/2
        graphx = (Visualizer.X - graph_width * distance)//2
        raduis = 30 - graph_width
        width = 8 - int(graph_width/2)
        pygame.display.set_caption(Visualizer.title)
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            self.screen.fill("pink")
            for zone in zones:
                x = graphx + distance * zone.x
                y = graphy + 100*zone.y
                pygame.draw.circle(self.screen, "black", (x, y), raduis, width)

            pygame.display.flip()