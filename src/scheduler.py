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
                j = 1
                bottleneck = float("inf")
                for zone in path:
                    bottleneck = min(self.graph.zones[zone].max_drones, bottleneck)
                while j + 1 < len(path)-1:
                    connection = (path[j], path[j + 1])
                    if connection not in self.graph.connections.keys():
                        connection = (path[j + 1], path[j])
                    bottleneck = min(
                        self.graph.connections[connection].max_capacity, bottleneck
                    )
                    j += 1
                print(path)
                p = Path(i, path, cost, bottleneck)
                processed_path.append(p)
                i += 1
        return processed_path

    def set_paths(self):
        paths = self.prepare_paths_for_assignment()
        for drone in self.drones:
            best_path = min(
                paths, key=lambda x: x.cost + (x.current_drone * (1 / x.bottleneck))
            )
            drone.path = best_path.path
            best_path.current_drone += 1

    def run(self):
        self.set_paths()
        end_zone = self.graph.end_zone.name
        while self.drones_not_reached_end is False:
            output = []

            #state 1: all transit drones should land to their destination
            for drone in self.drones:
                if self.turns_count == drone.transit_turn:
                    drone.current_zone = drone.transit_to
                    drone.transit_to = None
                    drone.transit_turn = -1
                    drone.just_landed = True
                else:
                    drone.just_landed = False

            #state 2: In transit or move to next destination
            for drone in self.drones:
                if drone.just_landed:
                    continue
                if drone.current_zone == self.graph.end_zone.name:
                    continue
                if drone.transit_to is not None:
                    continue
                zone_name = drone.path[drone.path.index(drone.current_zone) + 1]
                next_zone = self.graph.zones[zone_name]
                
                key_conn = self.reservation_table.connection_key(drone.current_zone, zone_name)
                connection =  self.graph.connections.get((drone.current_zone, zone_name)) or self.graph.connections.get((zone_name, drone.current_zone))
                link_capacity = connection.max_capacity

                conn_ok = self.reservation_table.is_available(self.turns_count, key_conn, link_capacity)

                if next_zone.zone_type == "restricted":
                    if zone_name == end_zone:
                        zone_ok = True
                    else:
                        zone_ok = self.reservation_table.is_available(self.turns_count + 1, zone_name, next_zone.max_drones)
                    if zone_ok and conn_ok:
                        self.reservation_table.reserve(self.turns_count + 1, zone_name, drone)
                        self.reservation_table.reserve(self.turns_count, key_conn, drone)
                        drone.transit_to = zone_name
                        drone.transit_turn = self.turns_count + 1
                else:
                    if zone_name == end_zone:
                        zone_ok = True
                    else:
                        zone_ok = self.reservation_table.is_available(self.turns_count, zone_name, next_zone.max_drones) 
                    if zone_ok and conn_ok:
                        self.reservation_table.reserve(self.turns_count, zone_name, drone)
                        self.reservation_table.reserve(self.turns_count, key_conn, drone)
                        drone.current_zone = zone_name

            self.turns_count += 1
            self.drones_not_reached_end = all(
                drone.current_zone == end_zone for drone in self.drones
            )
            # print(' '.join(output))
            if self.turns_count > 10000:
                print("ERROR: possible deadlock")
                break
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


"""
 for drone in self.drones:
                is_restricted = 0
                if drone.current_zone != end_zone:
                    index = drone.path.index(drone.current_zone) + 1
                    zone_name = drone.path[index]
                    zone = self.graph.zones[zone_name]
                    current_zone =  self.graph.zones[drone.current_zone]
                    if zone.zone_type == "restricted":
                        is_restricted = 1
                    if self.reservation_table.is_available(
                        self.turns_count,
                        zone_name,
                        self.graph.zones[zone_name].max_drones,
                    ):
                        key_conn = self.reservation_table.connection_key(drone.current_zone, zone_name)
                        connection =  self.graph.connections.get((drone.current_zone, zone_name)) or self.graph.connections.get((zone_name, drone.current_zone))
                        link_capacity = connection.max_capacity

                        if self.reservation_table.is_available(
                                self.turns_count,
                                key_conn,
                                link_capacity,
                            ): 
                            self.reservation_table.reserve(
                                self.turns_count, zone_name, drone
                            )
                            self.reservation_table.reserve(
                                self.turns_count, key_conn, drone
                            )
                            if is_restricted and drone.transit_turn == -1:
                                self.reservation_table.reserve(
                                    self.turns_count + 1, zone_name, drone
                                )
                                drone.transit_to = zone
                                drone.transit_turn = 1
                            else:
                                drone.current_zone = zone_name
                                drone.transit_to = None
                                drone.transit_turn = -1
                            output.append(f"{drone.id}-{drone.current_zone}")




"""