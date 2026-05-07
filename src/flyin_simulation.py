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
        path = graph.dijkstras()
        for i in range(0,1):
            drones.append(Drone(i,
                                graph.start_zone.name,
                                graph.start_zone.x,
                                graph.start_zone.y,
                                path))
        
        

        visualizer = Visualizer(graph, drones)
        visualizer.run()
