from parser import Map_parser
from models.graph import Graph

class FlyinSimulation:
    def __init__(self, file_path):
        self.file_path = file_path

    def run(self):
        parser = Map_parser(self.file_path)
        parsed_map = parser.parse_map()
        graph = Graph()
        graph.graph_initializer(parsed_map)
        graph.bfs_algo()
        print(graph.dijkstras())

