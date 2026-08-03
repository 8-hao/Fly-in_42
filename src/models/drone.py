from random import randint
from typing import List, Optional, Tuple


class Drone:
    colors: List[Tuple[int, int, int]] = [
        (100, 200, 255),
        (255, 150, 50),
        (150, 255, 100),
        (255, 100, 150),
        (200, 150, 255),
        (255, 220, 50),
        (50, 255, 200),
        (255, 80, 80),
        (80, 255, 255),
        (255, 180, 100),
        (180, 100, 255),
        (100, 255, 150),
        (255, 100, 200),
        (50, 180, 255),
        (255, 255, 100),
        (100, 255, 255),
        (255, 130, 80),
        (160, 255, 60),
        (220, 80, 255),
        (80, 220, 180),
        (255, 200, 150),
        (140, 180, 255),
        (255, 60, 120),
        (60, 255, 130),
        (255, 160, 220),
        (100, 140, 255),
        (200, 255, 100),
        (255, 100, 60),
        (60, 200, 240),
        (240, 180, 255),
    ]

    def __init__(
        self, id: int, current_zone: str, start_x: float, start_y: float
    ) -> None:
        """Initialize a Drone instance."""
        self.id: str = "D" + str(id)
        self.current_zone: str = current_zone
        self.current_x: float = start_x
        self.current_y: float = start_y
        self.next_zone: str = ""
        self.path: List[str] = []
        self.transit_to: Optional[str] = None
        self.transit_turn: int = -1
        self.just_landed: bool = False

        # for animation
        self.drone_tail: List[Tuple[float, float]] = []
        self.color: Tuple[int, int, int] = Drone.colors[
            randint(0, len(Drone.colors) - 1)
        ]

    def __str__(self) -> str:
        """Return a human-readable representation of the drone."""
        return f"{self.id}-{self.current_zone}"
