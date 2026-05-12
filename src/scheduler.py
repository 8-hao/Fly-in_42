from models.reservationTable import ReservationTable
class Scheduler:
    def __init__(self, drones, graph):
        self.drones = drones
        self.graph = graph
        self.reservation_table = ReservationTable()
        self.drones_not_reached_end = False
        self.turns_count = 0

    def set_paths(self):
        path = self.graph.dijkstras()
        for drone in self.drones:
            for zone in path:
                drone.path.append(zone)

    def run(self):
        self.set_paths()
        end_zone = self.graph.end_zone.name
        while self.drones_not_reached_end is False:
            output = []
            for drone in self.drones:
                if drone.current_zone != end_zone:
                    index = drone.path.index(drone.current_zone)+1
                    zone_name = drone.path[index]
                    if self.reservation_table.is_available(self.turns_count, zone_name, self.graph.zones[zone_name].max_drones):
                        self.reservation_table.reserve(self.turns_count, zone_name, drone)
                        drone.current_zone = zone_name
                        output.append(f'{drone.id}-{drone.current_zone}')
            self.turns_count += 1
            self.drones_not_reached_end = all(drone.current_zone == end_zone for drone in self.drones)
            #print(' '.join(output))
        return self.reservation_table.turns

"""
can drone move to next zone?
    → ask reservation table is_available
    → if yes: call reserve, then update drone position
    → if no: drone waits (don't call reserve)

"""

"""
parse → build graph → create N drones → 
create scheduler(graph, drones) → 
scheduler.assign_paths() → 
scheduler.schedule_all_drones() → 
turns = scheduler.build_turn_states() → 
print terminal output from turns → 
visualizer(graph, turns).run()
"""