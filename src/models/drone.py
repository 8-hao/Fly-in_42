class Drone:

    def __init__(self, id, current_zone):
        self.id = "D"+str(id)
        self.current_zone = current_zone
        self.path = []

    def __str__(self):
        return f"{self.id}-{self.current_zone}"
