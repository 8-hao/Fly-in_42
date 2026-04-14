
class ParsedMap:
    def __init__(self, nb_drones):
        self.nb_drones = nb_drones
        self.zones = []
        self.connections = []
    
    def add_zones(self, zone):
        self.zones.append(zone)
    
    def add_connection(self, connection):
        self.connections.append(connection)