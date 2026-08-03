from typing import Dict, List
from .drone import Drone


class ReservationTable:
    """Tracks zone and connection reservations per simulation turn."""

    def __init__(self) -> None:
        """Initialize an empty ReservationTable instance."""
        self.turns: Dict[int, Dict[str, List[Drone]]] = {}

    def is_available(self, turn: int, zone_name: str, max_cap: int) -> bool:
        """Check whether a zone/connection has free capacity on a turn."""
        if turn not in self.turns.keys():
            return True
        if zone_name not in self.turns[turn].keys():
            return True
        if len(self.turns[turn][zone_name]) < max_cap:
            return True
        return False

    def reserve(self, turn: int, zone_name: str, drone: Drone) -> None:
        """Reserve a slot for a drone on a given turn and zone/connection."""
        if turn not in self.turns.keys():
            self.turns[turn] = {}
        if zone_name not in self.turns[turn].keys():
            self.turns[turn][zone_name] = []
        self.turns[turn][zone_name].append(drone)

    def connection_key(self, zone1: str, zone2: str) -> str:
        """Build a canonical key identifying a connection regardless of
        traversal direction."""
        return f"{max(zone1, zone2)}-{min(zone1, zone2)}"
