from typing import List
from models.zone import Zone
from models.connection import Connection


class ParsedMap:
    """Represents a parsed map with zones and connections."""
    def __init__(self, nb_drones: int) -> None:
        """Initialize a ParsedMap instance."""
        self.nb_drones: int = nb_drones
        self.zones: List[Zone] = []
        self.connections: List[Connection] = []

    def add_zones(self, zone: Zone) -> None:
        """Add a zone to the parsed map."""
        self.zones.append(zone)

    def add_connection(self, connection: Connection):
        """Add a connection to the parsed map."""
        self.connections.append(connection)
