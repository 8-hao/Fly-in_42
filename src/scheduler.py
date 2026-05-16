from models.reservationTable import ReservationTable
from models.path import Path
class Scheduler:
    def __init__(self, drones, graph):
        self.drones = drones
        self.graph = graph
        self.reservation_table = ReservationTable()
        self.drones_not_reached_end = False
        self.turns_count = 0

    def prepare_paths_for_assignment(self):
        processed_path = []
        i = 1
        data = self.graph.yen_algorithm()
        for cost, paths in data.items():
            for path in paths:
                j = 0
                bottleneck = float('inf')
                for zone in path:
                    bottleneck = min(self.graph.zones[zone].max_drones, bottleneck)
                while j+1 < len(path):
                    connection = (path[i], path[i+1])
                    if connection not in self.graph.connections.keys():
                        connection = (path[i+1], path[i])
                    bottleneck = min(self.graph.connections[connection].max_capacity, bottleneck)
                    j += 1
                p = Path(i, path, cost, bottleneck)
                processed_path.append(p)
                i += 1
        return processed_path

    def set_paths(self):
        paths = self.prepare_paths_for_assignment()
        for path in paths:
            print(path.path)
        for drone in self.drones:
            costs = []
            for path in paths:
                costs.append(path.cost+(path.current_drone*(1/path.bottleneck)))
            cost = min(costs)
            path = paths[costs.index(cost)]
            drone.path = paths[costs.index(cost)].path
            path.current_drone += 1 

    def run(self):
        self.set_paths()
        end_zone = self.graph.end_zone.name
        while self.drones_not_reached_end is False:
            output = []
            for drone in self.drones:
                is_restricted = 0
                if drone.current_zone != end_zone:
                    index = drone.path.index(drone.current_zone)+1
                    zone_name = drone.path[index]
                    zone = self.graph.zones[zone_name]
                    if zone.zone_type == "restricted":
                        is_restricted = 1
                    if self.reservation_table.is_available(self.turns_count, zone_name, self.graph.zones[zone_name].max_drones):
                        self.reservation_table.reserve(self.turns_count, zone_name, drone)
                        if is_restricted:
                            self.reservation_table.reserve(self.turns_count+1, zone_name, drone)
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