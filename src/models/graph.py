from models.parsed_map import ParsedMap
class Graph:
    def __init__(self):
        self.zones = {}
        self.connections = []
    
    def graph_initializer(self, parsedMap:ParsedMap):
        self.zones = {zone.name:zone for zone in parsedMap.zones}
        self.connections = {connection.edge:connection for connection in parsedMap.connections}
