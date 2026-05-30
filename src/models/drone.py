class Drone:

    def __init__(self, id, current_zone, start_x, start_y, image_path):
        self.id = "D" + str(id)
        self.current_zone = current_zone
        self.current_x = start_x
        self.current_y = start_y
        self.image_path = image_path
        self.next_zone = ""
        self.path = []
        self.transit_to = None
        self.transit_turn = -1
        #self.path_index = 0


    def __str__(self):
        return f"{self.id}-{self.current_zone}"
