from typing import Tuple


class Connection:
    """Represents a connection between two
    zones in the drone routing network."""

    def __init__(self, zone1: str, zone2: str, max_capacity: int) -> None:
        """Initialize a Zone instance"""
        self.edge: Tuple[str, str] = (zone1, zone2)
        self.max_capacity: int = max_capacity
