from parser import Map_parser
from models.graph import Graph
from models.drone import Drone
from visualization import Visualizer
from scheduler import Scheduler
from typing import Dict, List


class FlyinSimulation:
    def __init__(self, file_path: str) -> None:
        self.file_path = file_path

    def run(self) -> None:
        drones = []
        parser = Map_parser(self.file_path)
        parsed_map = parser.parse_map()
        graph = Graph(parsed_map)
        graph.graph_initializer()
        result = graph.is_disconnected()
        if float("inf") in result.values():
            raise ValueError("This graph is diconnected")
        assert graph.start_zone is not None
        for i in range(0, parsed_map.nb_drones):
            drones.append(
                Drone(
                    i,
                    graph.start_zone.name,
                    graph.start_zone.x,
                    graph.start_zone.y,
                )
            )
        Scheduler(drones, graph)
        scheduler = Scheduler(drones, graph)
        turns = scheduler.run()
        self.output_turns(turns)
        visualizer = Visualizer(graph, drones, turns)
        visualizer.run()

    def output_turns(self, turns: Dict[int, Dict[str, List[Drone]]]) -> None:
        for _, planning in turns.items():
            for zone_name, drones in planning.items():
                for drone in drones:
                    print(f"{drone.id}-{zone_name}", end=" ", flush=True)
            print("")
