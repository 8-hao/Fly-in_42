from models.reservationTable import ReservationTable
from typing import Dict, List
from models.path import Path
from models.drone import Drone
from models.graph import Graph


class Scheduler:
    """Schedules drone movements turn by turn while respecting
    capacity and movement constraints."""

    def __init__(self, drones: List[Drone], graph: Graph) -> None:
        """Initialize a Scheduler instance."""
        self.drones: List[Drone] = drones
        self.graph: Graph = graph
        self.reservation_table: ReservationTable = ReservationTable()
        self.drones_not_reached_end: bool = False
        self.turns_count: int = 0

    def prepare_paths_for_assignment(self) -> List[Path]:
        """Build the list of candidate paths, each annotated with its
        cost and its bottleneck capacity."""
        processed_path: List[Path] = []
        i = 1
        data = self.graph.yen_algorithm()
        for cost, paths in data.items():
            for path in paths:
                j = 1
                bottleneck = float("inf")
                for zone in path:
                    bottleneck = min(self.graph.zones[zone].max_drones,
                                     bottleneck)
                while j + 1 < len(path) - 1:
                    connection = (path[j], path[j + 1])
                    if connection not in self.graph.connections.keys():
                        connection = (path[j + 1], path[j])
                    bottleneck = min(
                        self.graph.connections[connection].max_capacity,
                        bottleneck)
                    j += 1
                p = Path(i, path, cost, int(bottleneck))
                processed_path.append(p)
                i += 1
        return processed_path

    def set_paths(self) -> None:
        """Assign each drone to its best available candidate path."""
        paths = self.prepare_paths_for_assignment()
        for drone in self.drones:
            best_path = min(
                paths, key=lambda x: x.cost+(x.current_drone*(1/x.bottleneck))
            )
            drone.path = best_path.path
            best_path.current_drone += 1

    def run(self) -> Dict[int, Dict[str, List[Drone]]]:
        """Run the turn-by-turn simulation until every drone reaches
        the end zone, and return the resulting reservation table."""
        assert self.graph.end_zone is not None
        self.set_paths()
        end_zone = self.graph.end_zone.name
        while self.drones_not_reached_end is False:

            # state 1: all transit drones should land to their destination
            for drone in self.drones:
                if self.turns_count == drone.transit_turn:
                    assert drone.transit_to is not None
                    drone.current_zone = drone.transit_to
                    drone.transit_to = None
                    drone.transit_turn = -1
                    drone.just_landed = True
                else:
                    drone.just_landed = False

            # state 2: In transit or move to next destination
            for drone in self.drones:
                if drone.just_landed:
                    continue
                if drone.current_zone == self.graph.end_zone.name:
                    continue
                if drone.transit_to is not None:
                    continue
                zone_name = drone.path[drone.path.index(drone.current_zone)+1]
                next_zone = self.graph.zones[zone_name]

                key_conn = self.reservation_table.connection_key(
                    drone.current_zone, zone_name
                )
                connection = self.graph.connections.get(
                    (drone.current_zone, zone_name)
                ) or self.graph.connections.get((zone_name,
                                                 drone.current_zone))
                assert connection is not None
                link_capacity = connection.max_capacity

                conn_ok = self.reservation_table.is_available(
                    self.turns_count, key_conn, link_capacity
                )

                if next_zone.zone_type == "restricted":
                    if zone_name == end_zone:
                        zone_ok = True
                    else:
                        zone_ok = self.reservation_table.is_available(
                            self.turns_count + 1, zone_name,
                            next_zone.max_drones
                        )
                    if zone_ok and conn_ok:
                        self.reservation_table.reserve(
                            self.turns_count + 1, zone_name, drone
                        )
                        self.reservation_table.reserve(
                            self.turns_count, key_conn, drone
                        )
                        drone.transit_to = zone_name
                        drone.transit_turn = self.turns_count + 1
                else:
                    if zone_name == end_zone:
                        zone_ok = True
                    else:
                        zone_ok = self.reservation_table.is_available(
                            self.turns_count, zone_name, next_zone.max_drones
                        )
                    if zone_ok and conn_ok:
                        self.reservation_table.reserve(
                            self.turns_count, zone_name, drone
                        )
                        drone.current_zone = zone_name

            self.turns_count += 1
            self.drones_not_reached_end = all(
                drone.current_zone == end_zone for drone in self.drones
            )
            if self.turns_count > 10000:
                print("ERROR: possible deadlock")
                break
        return self.reservation_table.turns
