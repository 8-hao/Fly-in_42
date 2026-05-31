from typing import Dict, List


class ReservationTable:
    def __init__(self):
        self.turns: Dict[int, Dict[str, List[str]]] = {}

    def is_available(self, turn: int, zone_name: str, max_cap: int) -> bool:
        if turn not in self.turns.keys():
            return True
        if zone_name not in self.turns[turn].keys():
            return True
        if len(self.turns[turn][zone_name]) < max_cap:
            return True
        return False

    def reserve(self, turn: int, zone_name: str, drone):
        if turn not in self.turns.keys():
            self.turns[turn] = {}
        if zone_name not in self.turns[turn].keys():
            self.turns[turn][zone_name] = []
        self.turns[turn][zone_name].append(drone)

    def connection_key(self, zone1, zone2):
        return f"{max(zone1, zone2)}-{min(zone1, zone2)}"
