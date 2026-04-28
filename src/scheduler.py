

class Scheduler:
    def __init__(self, drones, graph):
        self.drones = drones
        self.graph = graph

    def set_paths(self):
        path = self.graph.dijkstras()
        for drone in self.drones:
            for zone in path:
                drone.path.append(zone)