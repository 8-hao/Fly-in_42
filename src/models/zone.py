class Zone:
    """Represents a zone in the drone routing network."""

    costs: dict[str, int] = {
        "normal": 1,
        "blocked": 10**100,
        "restricted": 2,
        "priority": 1,
    }

    def __init__(
        self,
        name: str,
        x: int,
        y: int,
        color: str,
        zone_type: str,
        max_drones: int,
        hub_type: str,
    ) -> None:
        """Initialize a Zone instance"""
        self.name: str = name
        self.x: int = x
        self.y: int = y
        self.color: str = color
        self.zone_type: str = zone_type
        self.max_drones: int = max_drones
        self.hub_type: str = hub_type
        self.cost: int = Zone.costs[zone_type]
