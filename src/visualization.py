from enum import IntEnum
import pygame


class Values(IntEnum):
    SCREENX = 1280,
    SCREENY =  720



class Visualizer():
    def __init__(self, graph, drones, turns):
        self.graph = graph
        self.drones = drones
        self.turns = turns
    
    def run(self):
        pygame.init()
        screen = pygame.display.set_mode((Values.SCREENX, Values.SCREENY))
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
        pygame.quit()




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