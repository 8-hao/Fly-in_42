from models.parsed_map import ParsedMap
from collections import deque
class Graph:

    def __init__(self):
        self.start_zone = None
        self.zones = {}
        self.connections = {}
        self.neighbors= {}
        self.end_zone = None
    
    def graph_initializer(self, parsedMap:ParsedMap):
        self.zones = {zone.name:zone for zone in parsedMap.zones}
        self.connections = {connection.edge:connection for connection in parsedMap.connections}
        self.neighbors = {zone.name:[] for zone in parsedMap.zones}
        
        for connection in parsedMap.connections:
            zone1, zone2 = connection.edge
            self.neighbors[zone1].append(zone2)
            self.neighbors[zone2].append(zone1)
        for zone in parsedMap.zones:
            if zone.hub_type == 'start_hub':
                self.start_zone = zone 
            if zone.hub_type == 'end_hub':
                self.end_zone = zone 
    class tree:
        def __init__(self, parent, current, son):
            self.parent = parent 
            self.current = current
            self.son = son
        

    def bfs(self):
        '''parent[neighbor] = currentzone'''
        queue = deque()
        visited = set()
        path = []
        track = {}
        queue.append(self.start_zone)

        while queue:
            for neighbor in self.neighbors[queue[0].name]:
                if neighbor == self.end_zone.name:
                    p = neighbor
                    while p != self.start_zone.name:
                        path.append(p)
                        p = track[p]
                    path.append(p)
                    return path
                if neighbor not in visited:
                    queue.append(self.zones[neighbor])
                    track[queue[0]] =[self.zones[neighbor].name]
                    visited.add(queue[0].name)
            queue.popleft()
        return path
                


