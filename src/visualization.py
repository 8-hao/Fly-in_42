from enum import IntEnum
import pygame
from collections import deque

class Values(IntEnum):
    SCREENX = 1280,
    SCREENY =  720
    RADUIS = 35



class Visualizer():
    def __init__(self, graph, drones, turns):
        self.graph = graph
        self.drones = drones
        self.turns = turns

    def run(self):
        print(len(self.graph.zones))
        pygame.init()
        screen = pygame.display.set_mode((Values.SCREENX, Values.SCREENY))
        running = True
        not_end = 1
        while running:
            # process_input
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            if not_end:
                for turn, table in self.turns.items():
                    for zone_name, drone_list in table.items():
                        print(zone_name)
                    screen.fill((180, 80, 108))
                    self.draw_zones_connections(screen)
                    #render
                    pygame.display.update()
                    if turn+1 == len(self.turns):
                        not_end = 0
        pygame.quit()
    
    def draw_zones_connections(self, screen):
        max_x = max(zone.x for zone in self.graph.zones.values())
        connection_length = 180 - max_x *8 
        x, y = (Values.SCREENX - (max_x * connection_length)) /2 ,Values.SCREENY / 2
        font = pygame.font.SysFont(None, 13)
        self.draw_connections(screen, x, y, connection_length)
        for name, zone in self.graph.zones.items():
            zone_x = x + zone.x * connection_length
            zone_y = y + zone.y * connection_length
            text = zone.name +"("+str(zone.zone_type)+")"
            img = font.render(text, True, "BLACK")
            pygame.draw.circle(screen, zone.color, (zone_x, zone_y),Values.RADUIS)
            screen.blit(img, (zone_x - Values.RADUIS, zone_y +Values.RADUIS+10))
    
    def draw_connections(self, screen, x, y, connection_length):
        myqueue = deque()
        visited = set()

        myqueue.append(self.graph.start_zone.name)

        while myqueue:
            zone_name = myqueue.popleft()
            start_x = x + self.graph.zones[zone_name].x * connection_length
            start_y = y + self.graph.zones[zone_name].y * connection_length
            visited.add(zone_name)
            for neighbor in self.graph.neighbors[zone_name]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    myqueue.append(neighbor)
                    end_x = x + self.graph.zones[neighbor].x * connection_length
                    end_y = y + self.graph.zones[neighbor].y * connection_length
                    pygame.draw.line(screen, "WHITE", (start_x, start_y), (end_x, end_y), width=2)
    

"""
you can move rectangles using move() method -> creates a new rect
move_ip -> move in place move the same rect to another place

"""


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