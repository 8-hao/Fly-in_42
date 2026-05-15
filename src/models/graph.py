from models.parsed_map import ParsedMap
from collections import deque
import heapq
import copy
from exceptions import ConnectionError
class Graph:

    def __init__(self, parsedMap:ParsedMap):
        self.start_zone = None
        self.zones = {}
        self.connections = {}
        self.neighbors= {}
        self.end_zone = None
        self.turns = 0
        self.parsedMap = parsedMap
    
    def graph_initializer(self):
        self.zones = {zone.name:zone for zone in self.parsedMap.zones}
        self.connections = {connection.edge:connection for connection in  self.parsedMap.connections}
        self.neighbors = {zone.name:[] for zone in  self.parsedMap.zones}
        
        for connection in self.parsedMap.connections:
            zone1, zone2 = connection.edge
            self.neighbors[zone1].append(zone2)
            self.neighbors[zone2].append(zone1)
        for zone in self.parsedMap.zones:
            if zone.hub_type == 'start_hub':
                self.start_zone = zone
            if zone.hub_type == 'end_hub':
                self.end_zone = zone

    def bfs_algo(self):
        myqueue = deque()
        visited = set()
        path = []
        tree = {}
        
        myqueue.append(self.start_zone)
        visited.add(self.start_zone)
        while myqueue:
            if myqueue[0].name == self.end_zone.name:
                q = myqueue[0].name
                while q != self.start_zone.name:
                    path.append(q)
                    q = tree[q]
                path.append(q)
                return path[-1::-1]
            for zone in self.neighbors[myqueue[0].name]:
                if self.zones[zone] not in visited:
                    myqueue.append(self.zones[zone])
                    tree[zone] =  myqueue[0].name
                    visited.add(self.zones[zone])
            myqueue.popleft()
        if len(path) == 0:
            raise ConnectionError()
        return path

    def dijkstras(self, neighbors):
        distance = {zone:float('inf') for zone in self.zones.keys()}
        distance[self.start_zone.name] = 0

        track = {}
        heap = []
        path = []
    
        heapq.heappush(heap, (0, self.start_zone.name))
        while heap:
            cost, name = heapq.heappop(heap)
            if distance[name] < cost:
                continue
            
            if name == self.end_zone.name:
                q = name
                self.turns = cost
                while q != self.start_zone.name:
                    path.append(q)
                    q = track[q]
                path.append(q)
                return (cost, path[::-1])


            for neighbor in neighbors[name]:
                current_zone = self.zones[neighbor]
                if distance[neighbor] > cost + current_zone.cost:
                    c = cost + current_zone.cost
                    heapq.heappush(heap, (c, neighbor))
                    distance[neighbor] = c
                    track[neighbor] = name
        return (0,path)
    
    def yen_algorithm(self):
        original_neighbors =copy.deepcopy(self.neighbors)
        cost, A = self.dijkstras(original_neighbors)

        B = []
        paths = {}

        paths[cost] = []
        paths[cost].append(A)
        heapq.heappush(B, (cost, A))
        while B:
            co, path= heapq.heappop(B)
            i = 0
            while i+1 < len(path):
                connections = copy.deepcopy(original_neighbors)
                connections[path[i]].remove(path[i+1])
                connections[path[i+1]].remove(path[i])
                c, result = self.dijkstras(connections)
                if len(result) != 0 and result != None:
                    if c not in paths.keys():
                        paths[c] = []
                    if result not in paths[c]:
                        paths[c].append(result)
                        heapq.heappush(B, (c, result))
                i+=1
        print(paths)
        return sorted(paths, key=lambda x:x)


