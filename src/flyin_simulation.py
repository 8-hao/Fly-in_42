from parser import Map_parser
from models.graph import Graph
from models.drone import Drone
from visualization import Visualizer
from scheduler import Scheduler


class FlyinSimulation:
    def __init__(self, file_path):
        self.file_path = file_path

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
                )
            )
        scheduler = Scheduler(drones, graph)
        turns = scheduler.run()
        # for key,value in turns.items():
        #     print(f"{key}:", end='')
        #     for k,val in value.items():
        #         print(f"-{k}:",end='')
        #         for d in val:
        #             print(f"{d}",end=' ')
        #   print("")
        print(turns)
        visualizer = Visualizer(graph, drones, turns)
        visualizer.run()
