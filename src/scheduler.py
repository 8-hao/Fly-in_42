from models.reservationTable import ReservationTable
class Scheduler:
    def __init__(self, drones, graph):
        self.drones = drones
        self.graph = graph
        self.reservation_table = ReservationTable()
        self.drones_reached_end = 0
        self.turns = 0

    def set_paths(self):
        path = self.graph.dijkstras()
        for drone in self.drones:
            for zone in path:
                drone.path.append(zone)

    def run(self):
        self.set_paths()
        while self.drones_reached_end != len(self.drones):
            self.reservation_table.turns[self.turns] = {}
            for drone in self.drones:
                if drone.current_zone != self.graph.end_zone.name:
                    ...



            self.reservation_table.turns += 1


"""
can drone move to next zone?
    → ask reservation table is_available
    → if yes: call reserve, then update drone position
    → if no: drone waits (don't call reserve)

"""