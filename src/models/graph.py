# graph.py
from .parsed_map import ParsedMap
from .zone import Zone
from collections import deque
from typing import Dict, List, Tuple, Optional, Any
import heapq
import copy
from exceptions import ConnectionError


class Graph:
    """Represents the drone routing graph."""

    def __init__(self, parsedMap: ParsedMap) -> None:
        """Initialize a Graph instance."""
        self.start_zone: Optional[Zone] = None
        self.zones: Dict[str, Zone] = {}
        self.connections: Dict[Tuple[str, str], Any] = {}
        self.neighbors: Dict[str, List[str]] = {}
        self.end_zone: Optional[Zone] = None
        self.turns: int = 0
        self.parsedMap: ParsedMap = parsedMap

    def graph_initializer(self) -> None:
        """Initialize the graph from the parsed map."""
        self.zones = {zone.name: zone for zone in self.parsedMap.zones}
        self.connections = {
            connection.edge: connection
            for connection in self.parsedMap.connections
        }
        self.neighbors = {zone.name: [] for zone in self.parsedMap.zones}

        for connection in self.parsedMap.connections:
            zone1, zone2 = connection.edge
            self.neighbors[zone1].append(zone2)
            self.neighbors[zone2].append(zone1)
        for zone in self.parsedMap.zones:
            if zone.hub_type == "start_hub":
                self.start_zone = zone
            if zone.hub_type == "end_hub":
                self.end_zone = zone

    def bfs_algo(self) -> List[str]:
        """Find a path using BFS algorithm."""

        assert self.start_zone is not None
        assert self.end_zone is not None

        myqueue: deque[Zone] = deque()
        visited: set[Zone] = set()
        path: List[str] = []
        tree: Dict[str, str] = {}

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
                    tree[zone] = myqueue[0].name
                    visited.add(self.zones[zone])
            myqueue.popleft()
        if len(path) == 0:
            raise ConnectionError()
        return path

    def is_disconnected(self) -> Dict[str, float]:
        """Check if the graph is connected or not"""
        assert self.start_zone is not None
        assert self.end_zone is not None
        distance: Dict[str, float] = {
                    zone: float("inf") for zone in self.zones.keys()}
        distance[self.start_zone.name] = 0
        heap: List[Tuple[float, str]] = []
        heapq.heappush(heap, (0, self.start_zone.name))
        while heap:
            cost, name = heapq.heappop(heap)
            if distance[name] < cost:
                continue
            if name == self.end_zone.name:
                return distance

            for neighbor in self.neighbors[name]:
                current_zone = self.zones[neighbor]
                if distance[neighbor] > cost + current_zone.cost:
                    c = cost + current_zone.cost
                    heapq.heappush(heap, (c, neighbor))
                    distance[neighbor] = c
        return distance

    def dijkstras(
        self,
        neighbors: Dict[str, List[str]]
    ) -> Tuple[int, List[str]]:
        """Find shortest path using Dijkstra's algorithm."""
        assert self.start_zone is not None
        assert self.end_zone is not None
        distance: Dict[str, float] = {
            zone: float("inf") for zone in self.zones.keys()}
        distance[self.start_zone.name] = 0
        track: Dict[str, str] = {}
        heap: List[Tuple[float, str]] = []
        path: List[str] = []

        heapq.heappush(heap, (0, self.start_zone.name))
        while heap:
            cost, name = heapq.heappop(heap)
            if distance[name] < cost:
                continue

            if name == self.end_zone.name:
                q = name
                self.turns = int(cost)
                while q != self.start_zone.name:
                    path.append(q)
                    q = track[q]
                path.append(q)
                return (int(cost), path[::-1])

            for neighbor in neighbors[name]:
                current_zone = self.zones[neighbor]
                base_cost: float = current_zone.cost

                if current_zone.zone_type == "priority":
                    base_cost -= 0.1

                if distance[neighbor] > cost + base_cost:
                    c = cost + base_cost
                    heapq.heappush(heap, (c, neighbor))
                    distance[neighbor] = c
                    track[neighbor] = name
        return (0, path)

    def yen_algorithm(self) -> Dict[int, List[List[str]]]:
        """Find k shortest paths using Yen's algorithm."""

        assert self.start_zone is not None
        assert self.end_zone is not None

        original_neighbors = copy.deepcopy(self.neighbors)
        cost, A = self.dijkstras(original_neighbors)

        B: List[Tuple[int, List[str]]] = []
        paths: Dict[int, List[List[str]]] = {}

        paths[cost] = []
        paths[cost].append(A)
        heapq.heappush(B, (cost, A))
        while B:
            _, path = heapq.heappop(B)
            i = 0
            while i + 1 < len(path):
                connections = copy.deepcopy(original_neighbors)
                connections[path[i]].remove(path[i + 1])
                connections[path[i + 1]].remove(path[i])
                c, result = self.dijkstras(connections)
                if len(result) != 0 and result is not None:
                    if c not in paths.keys():
                        paths[c] = []
                    if result not in paths[c]:
                        paths[c].append(result)
                        heapq.heappush(B, (c, result))
                i += 1
        return paths
