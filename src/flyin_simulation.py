from parser import Map_parser
from models.graph import Graph
from visualization import Visualizer

class FlyinSimulation:
    def __init__(self, file_path):
        self.file_path = file_path

    def run(self):
        parser = Map_parser(self.file_path)
        parsed_map = parser.parse_map()

        graph = Graph(parsed_map)
        graph.graph_initializer()


        graph.bfs_algo()
        graph.dijkstras()

        visualizer = Visualizer(graph)
        visualizer.run()
