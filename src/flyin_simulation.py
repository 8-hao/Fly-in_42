from parser import Map_parser
from models.graph import Graph
from visualization import Visualizer

class FlyinSimulation:
    def __init__(self, file_path):
        self.file_path = file_path

    def run(self):
        parser = Map_parser(self.file_path)
        parsed_map = parser.parse_map()
        graph = Graph()
        visualizer = Visualizer()
        graph.graph_initializer(parsed_map)
        graph.bfs_algo()
        print(graph.dijkstras())
        print(graph.turns)
        visualizer.run([graph.zones[g] for g in graph.zones], graph.start_zone.x, graph.end_zone.x)
