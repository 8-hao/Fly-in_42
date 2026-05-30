from random import randint
class Drone:
    colors = [
                (100, 200, 255),  # sky blue
                (255, 150,  50),  # orange
                (150, 255, 100),  # lime green
                (255, 100, 150),  # pink
                (200, 150, 255),  # purple
                (255, 220,  50),  # yellow
                ( 50, 255, 200),  # mint
                (255,  80,  80),  # red
                ( 80, 255, 255),  # cyan
                (255, 180, 100),  # peach
                (180, 100, 255),  # violet
                (100, 255, 150),  # seafoam
                (255, 100, 200),  # magenta
                ( 50, 180, 255),  # cornflower
                (255, 255, 100),  # bright yellow
                (100, 255, 255),  # ice blue
                (255, 130,  80),  # coral
                (160, 255,  60),  # yellow green
                (220,  80, 255),  # orchid
                ( 80, 220, 180),  # teal
                (255, 200, 150),  # apricot
                (140, 180, 255),  # periwinkle
                (255,  60, 120),  # rose
                ( 60, 255, 130),  # emerald
                (255, 160, 220),  # blush
                (100, 140, 255),  # blue
                (200, 255, 100),  # chartreuse
                (255, 100,  60),  # vermillion
                ( 60, 200, 240),  # azure
                (240, 180, 255),  # lavender
            ]
    def __init__(self, id, current_zone, start_x, start_y):
        self.id = "D" + str(id)
        self.current_zone = current_zone
        self.current_x = start_x
        self.current_y = start_y
        self.next_zone = ""
        self.path = []
        self.transit_to = None
        self.transit_turn = -1
        self.just_landed = False

        #for animation
        self.drone_tail = []
        self.color = Drone.colors[randint(0,len(Drone.colors)-1)]


    def __str__(self):
        return f"{self.id}-{self.current_zone}"
