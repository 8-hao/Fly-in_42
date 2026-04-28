
class Zone:
    costs = {"normal":1,
                "blocked":10**100,
                "restricted":2,
                "priority":1
            }

    def __init__(self, name, x, y, color, zone_type, max_drones, hub_type):
        self.name = name
        self.x = x
        self.y = y
        self.color = color
        self.zone_type = zone_type
        self.max_drones = max_drones
        self.hub_type = hub_type
        self.cost = Zone.costs[zone_type]
        