from parser import Map_parser
from models.graph import Graph
from models.drone import Drone
from visualization import Visualizer
from scheduler import Scheduler
from models.reservationTable import ReservationTable


class FlyinSimulation:
    def __init__(self, file_path):
        self.file_path = file_path
        self.path = [
            "src/images/flyin.png",
            "src/images/c1.png",
            "src/images/cat.png",
            "src/images/cc.png",
        ]

    def run(self):
        drones = []
        parser = Map_parser(self.file_path)
        parsed_map = parser.parse_map()

        graph = Graph(parsed_map)
        graph.graph_initializer()
        for i in range(0, parsed_map.nb_drones):
            drones.append(
                Drone(
                    i,
                    graph.start_zone.name,
                    graph.start_zone.x,
                    graph.start_zone.y,
                    self.path[0],
                )
            )
        scheduler = Scheduler(drones, graph)
        turns = scheduler.run()
        print(turns)
        visualizer = Visualizer(graph, drones, turns)
        visualizer.run()
