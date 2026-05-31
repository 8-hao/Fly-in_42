class Path:
    def __init__(self, id, path, cost, bottleneck):
        self.id = id
        self.path = path
        self.cost = cost
        self.bottleneck = bottleneck
        self.current_drone = 0

    def __str__(self):
        return (f"path{self.id}: costs {self.cost},{self.bottleneck}"
                f"current_drones: {self.current_drone}")
