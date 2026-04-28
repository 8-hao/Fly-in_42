from parser import Map_parser
from models.graph import Graph
from models.drone import Drone
from visualization import Visualizer

class FlyinSimulation:
    def __init__(self, file_path):
        self.file_path = file_path

    def run(self):
        drones = []
        parser = Map_parser(self.file_path)
        parsed_map = parser.parse_map()

        graph = Graph(parsed_map)
        graph.graph_initializer()

        for i in range(1, parsed_map.nb_drones+1):
            drones.append(Drone(i, graph.start_zone.name))
        
        

        visualizer = Visualizer(graph, drones)
        visualizer.run()
