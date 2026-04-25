import pygame
from collections import deque
import time 

RED = (128, 0, 32)
class Visualizer:
    X = 1200
    Y = 800
    RADUIS = 50
    title = "Fly-in demo"
    background = (164, 125, 171)
    colors = [(139, 0, 0), (0, 0, 128), (144, 238, 144), (255, 234, 0)]
    points = [(100, 100), (200, 50), (300, 100), (250, 200), (150, 200)]

    def __init__(self, graph):
        self.running = True
        self.screen = pygame.display.set_mode((Visualizer.X, Visualizer.Y))
        self.graph = graph
        self.distance = 0
        self.clock = pygame.time.Clock()

    def run(self):
        graph_width = self.graph.end_zone.x - self.graph.start_zone.x
        self.distance = 180 - graph_width*8
        not_draw_zone = 1
        graphy = Visualizer.Y/2
        graphx = (Visualizer.X - graph_width * self.distance)//2
        path = self.graph.dijkstras()

        pygame.display.set_caption(Visualizer.title)
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            if not_draw_zone:
                self.screen.fill("black")
                self.draw_zones(graphx, graphy, graph_width)
                currentx = self.graph.start_zone.x + graphx
                currenty = self.graph.start_zone.y + graphy
                self.draw_drones(currentx, currenty)
                for zone in path[1:]:
                    zone = self.graph.zones[zone]
                    x = graphx + self.distance * int(zone.x)
                    y = graphy + 100 * int(zone.y)
                    while abs(currentx - x) > 1 or abs(currenty - y) > 1:
                        if currentx < x:
                            currentx += 0.4
                        if currentx > x:
                            currentx-=0.4
                        if currenty < y:
                            currenty += 0.4
                        if currenty > y:
                            currenty -= 0.4
                        self.screen.fill("black")
                        self.draw_zones(graphx, graphy, graph_width)
                        self.draw_drones(currentx, currenty)
                        pygame.display.flip()
                not_draw_zone = 0
            pygame.display.flip()
    
    def draw_zones(self, graphx, graphy, graph_width):
        raduis = 40 - graph_width
        #width = 6 - int(graph_width/2)
        width = 0
        zones = [self.graph.zones[g] for g in self.graph.zones]
        self.draw_connections(graphx, graphy)
        for zone in zones:
                color = "black" if zone.color == "none" else zone.color
                x = graphx + self.distance * zone.x
                y = graphy + 100*zone.y
                pygame.draw.circle(self.screen, color, (x, y), raduis, width)
    
    def draw_connections(self, graphx, graphy):
        visited = set()
        myqueue = deque()

        myqueue.append(self.graph.start_zone)

        while myqueue:
            zone_name, sx, sy = myqueue[0].name,  myqueue[0].x, myqueue[0].y
            sx = graphx + self.distance * sx
            sy = graphy + 100*sy
            visited.add(zone_name)
            for neighbor in self.graph.neighbors[zone_name]:
                if neighbor not in visited:
                    next_zone = self.graph.zones[neighbor]
                    x, y = next_zone.x, next_zone.y
                    x = graphx + self.distance * x
                    y = graphy + 100*y
                    pygame.draw.line(self.screen, "white", (sx,sy), (x,y), 6)
                    myqueue.append(next_zone)
            myqueue.popleft()

    def draw_drones(self, x, y):
        img = pygame.image.load('src/rose.png')
        img = pygame.transform.scale(img, (30, 30))
        img.convert()
        rect = img.get_rect()
        rect.center = x, y
        self.screen.blit(img, rect)


"""
Visualizer
  - graph:          Graph            (to know zone positions and connections)
  - turns:          list[TurnState]  (all pre-computed turns)
  - current_turn:   int              (which turn is currently displayed)
  - screen:         pygame surface
  - clock:          pygame clock

  - run()           → the pygame loop
  - handle_events() → keyboard input (space to pause, arrows to step)
  - render_frame()  → draws current turn
  -x draw_zones()    → draws all zone circles with correct colors
  -x draw_connections() → draws lines between connected zones
  - draw_drones()   → draws drone markers at their current positions
  - draw_ui()       → turn counter, drone count, stats


  while running:
    handle_events()      ← space to pause, right arrow to next turn
    render_frame()       ← draws turns[current_turn]
    if not paused and time_elapsed > turn_duration:
        current_turn += 1
    clock.tick(60)
"""