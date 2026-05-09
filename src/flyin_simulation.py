from parser import Map_parser
from models.graph import Graph
from models.drone import Drone
from visualization import Visualizer
from scheduler import Scheduler
from models.reservationTable import ReservationTable


class FlyinSimulation:
    def __init__(self, file_path):
        self.file_path = file_path

    def run(self):
        drones = []
        parser = Map_parser(self.file_path)
        parsed_map = parser.parse_map()

        graph = Graph(parsed_map)
        graph.graph_initializer()
        path = "images/flyin.png"
        for i in range(0,parsed_map.nb_drones):
            drones.append(Drone(i,
                                graph.start_zone.name,
                                graph.start_zone.x,
                                graph.start_zone.y,
                                path))

        scheduler = Scheduler(drones, graph)
        turns = scheduler.run()

        visualizer = Visualizer(graph, drones, turns)
        visualizer.run()
