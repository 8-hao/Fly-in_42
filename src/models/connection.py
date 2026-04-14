
class Connection:
    def __init__(self, zone1, zone2, max_capacity):
        self.edge = (zone1, zone2)
        self.max_capacity = max_capacity
