import pygame
from collections import deque
import time 


"""
    self.start_graph_x, self.start_graph_y : where i start drawing
    distance : distance between zones 
"""
RED = (128, 0, 32)
class Visualizer:
    X = 1200
    Y = 800
    RADUIS = 40
    title = "Fly-in demo"

    def __init__(self, graph, drones):
        self.running = True
        self.screen = pygame.display.set_mode((Visualizer.X, Visualizer.Y))
        self.graph = graph
        self.distance = 0
        self.drones = drones
        self.start_graph_x = 0
        self.start_graph_y = 0

    def run(self):
        graph_width = self.graph.end_zone.x - self.graph.start_zone.x
        self.distance = 180 - graph_width*8
        self.start_graph_y = Visualizer.Y/2
        self.start_graph_x = (Visualizer.X - graph_width * self.distance)//2

        pygame.display.set_caption(Visualizer.title)
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            for drone in self.drones:
                if drone.current_zone != self.graph.end_zone.name:
                    self.draw_drones(drone, graph_width)
            self.draw_zones(graph_width)
        
    def draw_drones(self, drone, graph_width):
        targetx = 0
        targety = 0
        current_x = self.start_graph_x + drone.current_x * self.distance
        current_y = self.start_graph_y + drone.current_y * 100
        index = drone.path.index(drone.current_zone) +1
        if index < len(drone.path):
            targetx = self.start_graph_x + self.graph.zones[drone.path[index]].x * self.distance
            targety = self.start_graph_y + self.graph.zones[drone.path[index]].y * 100
            drone.current_zone = drone.path[index]
            drone.current_x = self.graph.zones[drone.path[index]].x
            drone.current_y = self.graph.zones[drone.path[index]].y
        
        while current_x < targetx and current_y < targety:
            self.screen.fill("black")
            self.draw_zones(graph_width)
            img = pygame.image.load('src/rose.png')
            img = pygame.transform.scale(img, (30, 30))
            img.convert()
            rect = img.get_rect()
            rect.center = current_x, current_y
            self.screen.blit(img, rect)
            pygame.display.flip()
            current_x += 0.1
            current_y += 0.1
    
    def draw_zones(self,graph_width):
        raduis = Visualizer.RADUIS - graph_width
        zones = [self.graph.zones[g] for g in self.graph.zones]
        self.draw_connections()
        for zone in zones:
                color = "cyan" if zone.color == "none" else zone.color
                x = self.start_graph_x + self.distance * zone.x
                y = self.start_graph_y + 100*zone.y
                pygame.draw.circle(self.screen, color, (x, y), raduis, 0)
    
    def draw_connections(self):
        visited = set()
        myqueue = deque()

        myqueue.append(self.graph.start_zone)

        while myqueue:
            zone_name, sx, sy = myqueue[0].name,  myqueue[0].x, myqueue[0].y
            sx = self.start_graph_x + self.distance * sx
            sy = self.start_graph_y + 100*sy
            visited.add(zone_name)
            for neighbor in self.graph.neighbors[zone_name]:
                if neighbor not in visited:
                    next_zone = self.graph.zones[neighbor]
                    x, y = next_zone.x, next_zone.y
                    x = self.start_graph_x + self.distance * x
                    y = self.start_graph_y + 100*y
                    pygame.draw.line(self.screen, "white", (sx,sy), (x,y), 6)
                    myqueue.append(next_zone)
            myqueue.popleft()


"""
Visualizer
  - graph:          Graph            (to know zone positions and connections)
  - turns:          list[TurnState]  (all pre-computed turns)
  - current_turn:   int              (which turn is currently displayed)
  - screen:         pygame surface
  - clock:          pygame clock

  - x run()           → the pygame loop
  - handle_events() → keyboard input (space to pause, arrows to step)
  - render_frame()  → draws current turn
  -x draw_zones()    → draws all zone circles with correct colors
  -x draw_connections() → draws lines between connected zones
  -x draw_drones()   → draws drone markers at their current positions
  - draw_ui()       → turn counter, drone count, stats


  while running:
    handle_events()      ← space to pause, right arrow to next turn
    render_frame()       ← draws turns[current_turn]
    if not paused and time_elapsed > turn_duration:
        current_turn += 1
    clock.tick(60)
"""