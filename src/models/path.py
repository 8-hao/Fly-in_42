from typing import List


class Path:
    """Represents a candidate path from start to end zone."""
    def __init__(
        self, id: int, path: List[str], cost: int, bottleneck: int
    ) -> None:
        """Initialize a Path instance."""
        self.id: int = id
        self.path: List[str] = path
        self.cost: int = cost
        self.bottleneck: int = bottleneck
        self.current_drone: int = 0

    def __str__(self) -> str:
        """Return a human-readable representation of the path."""
        return (f"path{self.id}: costs {self.cost},{self.bottleneck}"
                f"current_drones: {self.current_drone}")
