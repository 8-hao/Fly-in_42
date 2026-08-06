from enum import IntEnum
import pygame
from collections import deque
from math import sqrt
from random import randint, choice, uniform
from typing import Dict, List, Tuple
from models.graph import Graph
from models.drone import Drone


class Values(IntEnum):
    SCREENX = 1880
    SCREENY = 1400
    RADUIS = 25
    SPEED = 1


class Star:
    """A single background star used for the animated sky."""

    def __init__(self) -> None:
        """Initialize a Star instance."""
        self.x: float = randint(0, Values.SCREENX)
        self.y: float = randint(0, Values.SCREENY)
        self.size: float = uniform(1, 2)
        self.speed: float = uniform(0.01, 0.09)
        self.color: Tuple[int, int, int] = choice(
            [
                (200, 200, 220),
                (180, 180, 255),
                (255, 240, 200),
            ]
        )
        self.dx: float = uniform(-self.speed * 0.2, self.speed * 0.2)
        self.dy: float = uniform(-self.speed * 0.25, self.speed * 0.25)


class Visualizer:
    """Renders the drone simulation using pygame."""
    def __init__(
        self,
        graph: Graph,
        drones: List[Drone],
        turns: Dict[int, Dict[str, List[Drone]]],
    ) -> None:
        """Initialize a Visualizer instance."""
        self.graph: Graph = graph
        self.drones: List[Drone] = drones
        self.turns: Dict[int, Dict[str, List[Drone]]] = turns
        self.screen: pygame.surface.Surface
        self.offset_x: float = 0
        self.offset_y: float = 0
        self.connection_length: float = 0
        self.zone_radius: int = 0
        self.turn_c: int = 0
        self.starts: List[Star] = [
            Star() for _ in range(250)
        ]
        self.text_font: pygame.font.Font | None = None
        self.number_font: pygame.font.Font | None = None
        self.paused: bool = True

    def run(self) -> None:
        """Run the pygame main loop for the visualization."""
        self.layout_initializer()
        pygame.init()
        self.screen = pygame.display.set_mode((Values.SCREENX, Values.SCREENY))
        self.text_font = pygame.font.Font(None, 30)
        self.number_font = pygame.font.Font(None, 40)
        running = True
        while running:
            self.events_handler()
            if self.paused:
                self.update_screen()
            self.render()

    def connection_key(self, zone1: str, zone2: str) -> str:
        """Build a canonical key identifying a connection."""
        return f"{max(zone1, zone2)}-{min(zone1, zone2)}"

    def update_screen(self) -> None:
        """Advance drone animation state by one simulation turn."""
        if self.turn_c == len(self.turns):
            return
        counter = 0
        for drone in self.drones:
            for zone_name, drones_list in self.turns[self.turn_c].items():
                if drone in drones_list:
                    if "-" not in zone_name:
                        drone.next_zone = zone_name
                    else:
                        _, zone2_name = zone_name.split("-")
                        zone2 = self.graph.zones[zone2_name]
                        if zone2.zone_type == "restricted":
                            drone.next_zone = zone_name
                        else:
                            drone.next_zone = zone2_name
            if drone.current_zone == drone.next_zone:
                counter += 1

        if counter != len(self.drones):
            for drone in self.drones:
                for zone_name, drones_list in self.turns[self.turn_c].items():
                    if drone in drones_list:
                        if "-" not in zone_name:
                            zone_obj = self.graph.zones[zone_name]
                            zx, zy = self.coordinates_converter(
                                (zone_obj.x, zone_obj.y)
                            )

                        else:
                            zone1_name, zone2_name = zone_name.split("-")

                            zone1 = self.graph.zones[zone1_name]
                            zone2 = self.graph.zones[zone2_name]

                            x1, y1 = zone1.x, zone1.y
                            x2, y2 = zone2.x, zone2.y

                            zx, zy = self.coordinates_converter(
                                ((x2 + x1) / 2, (y2 + y1) / 2)
                            )
                        if drone.current_x != zx or drone.current_y != zy:
                            self.mouve_to_next_zone(drone, zx, zy)
                        if drone.current_x == zx and drone.current_y == zy:
                            if "-" in zone_name:
                                _, zone2_name = zone_name.split("-")
                                zone2 = self.graph.zones[zone2_name]
                                if zone2.zone_type == "restricted":
                                    # stop here, this IS the destination
                                    drone.current_zone = zone_name
                                else:
                                    drone.current_zone = zone2_name
                            else:
                                drone.current_zone = zone_name
        else:
            self.turn_c += 1

    def mouve_to_next_zone(
        self, drone: Drone, zone_x: float, zone_y: float
    ) -> None:
        """Move a drone's animated position one animation step closer
        to its target zone coordinates."""
        current_x = drone.current_x
        current_y = drone.current_y

        dx = zone_x - current_x
        dy = zone_y - current_y

        distance = sqrt(dx**2 + dy**2)

        if distance < Values.SPEED:
            drone.current_x = zone_x
            drone.current_y = zone_y
        else:
            drone.current_x += (dx / distance) * Values.SPEED
            drone.current_y += (dy / distance) * Values.SPEED

    def layout_initializer(self) -> None:
        """Compute the screen layout (scale/offset) and place drones
        at the start zone."""
        assert self.graph.start_zone is not None
        max_x = max(zone.x for zone in self.graph.zones.values())
        min_x = min(zone.x for zone in self.graph.zones.values())

        max_y = max(zone.y for zone in self.graph.zones.values())
        min_y = min(zone.y for zone in self.graph.zones.values())

        w = max_x - min_x
        h = max_y - min_y

        num_zones = len(self.graph.zones)
        if num_zones <= 5:
            padding = 600
        else:
            padding = 100
        scale_x = (Values.SCREENX - 2 * padding) / w if w > 0 else 200
        scale_y = (Values.SCREENY - 2 * padding) / h if h > 0 else 200
        self.connection_length = min(scale_x, scale_y)

        self.offset_x = (Values.SCREENX - (w * self.connection_length)) // 2
        self.offset_y = (Values.SCREENY - (h * self.connection_length)) // 2

        for drone in self.drones:
            drone.current_x = self.offset_x + (
                self.graph.start_zone.x * self.connection_length
            )
            drone.current_y = self.offset_y + (
                self.graph.start_zone.y * self.connection_length
            )
            drone.next_zone = self.graph.start_zone.name
            drone.current_zone = self.graph.start_zone.name

    def events_handler(self) -> None:
        """Handle pygame events (quit, pause/resume)."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.paused = not self.paused

    def render(self) -> None:
        """Render a single animation frame."""
        self.sky_draw()
        self.draw_zones_connections()
        self.drones_draw()
        self.draw_hud()
        pygame.display.update()

    def draw_zones_connections(self) -> None:
        """Draw all zones and their connections."""
        self.draw_connections()
        for _, zone in self.graph.zones.items():
            zone_x, zone_y = self.coordinates_converter((zone.x, zone.y))
            pygame.draw.circle(
                self.screen, (30, 35, 50), (zone_x, zone_y), Values.RADUIS
            )
            try:
                pygame.Color(zone.color)
            except ValueError:
                color = "WHITE"
                zone.color = color
            pygame.draw.circle(
                self.screen, zone.color, (zone_x, zone_y), Values.RADUIS, 3
            )

    def draw_connections(self) -> None:
        """Draw the edges of the zone graph."""
        assert self.screen is not None
        assert self.graph.start_zone is not None
        myqueue: deque[str] = deque()
        visited = set()

        myqueue.append(self.graph.start_zone.name)

        while myqueue:
            zone_name = myqueue.popleft()
            start_x = (
                self.offset_x
                + self.graph.zones[zone_name].x * self.connection_length
            )
            start_y = (
                self.offset_y
                + self.graph.zones[zone_name].y * self.connection_length
            )
            visited.add(zone_name)
            for neighbor in self.graph.neighbors[zone_name]:
                if neighbor not in visited:
                    myqueue.append(neighbor)
                    end_x = (
                        self.offset_x
                        + self.graph.zones[neighbor].x * self.connection_length
                    )
                    end_y = (
                        self.offset_y
                        + self.graph.zones[neighbor].y * self.connection_length
                    )
                    pygame.draw.line(
                        self.screen,
                        "WHITE",
                        (start_x, start_y),
                        (end_x, end_y),
                        width=2,
                    )

    def drones_draw(self) -> None:
        """Draw every drone and its motion trail."""
        assert self.screen is not None
        for drone in self.drones:
            pygame.draw.circle(
                self.screen, drone.color,
                (drone.current_x, drone.current_y), 15
            )
            tail_raduis = 1
            for tail in drone.drone_tail:
                x, y = tail
                if tail_raduis >= 10:
                    tail_raduis = 10
                pygame.draw.circle(self.screen, drone.color,
                                   (x, y), tail_raduis)
                tail_raduis += 1
            if len(drone.drone_tail) == 30:
                drone.drone_tail.pop(0)
            drone.drone_tail.append((drone.current_x, drone.current_y))

    def coordinates_converter(
        self, coordinates: Tuple[float, float]
    ) -> Tuple[float, float]:
        """Convert graph coordinates into screen coordinates."""
        x, y = coordinates
        x = self.offset_x + x * self.connection_length
        y = self.offset_y + y * self.connection_length
        return (x, y)

    def sky_draw(self) -> None:
        """Draw the animated starry background."""
        assert self.screen is not None
        self.screen.fill((0, 0, 0))
        for s in self.starts:
            if s.x >= Values.SCREENX:
                s.x = randint(0, Values.SCREENX - 1)
            if s.y >= Values.SCREENY:
                s.y = randint(0, Values.SCREENY - 1)
            s.x = s.x + s.dx
            s.y = s.y + s.dy
            pygame.draw.circle(self.screen, s.color, (s.x, s.y), s.size)

    def draw_hud(self) -> None:
        """Draw the heads-up display showing the current turn count."""
        assert self.screen is not None
        assert self.text_font is not None
        assert self.number_font is not None
        obj = pygame.Rect(0, 0, 180, 100)
        pygame.draw.rect(self.screen, (0, 0, 0), obj, 0, 1)
        pygame.draw.rect(self.screen, (15, 20, 40), obj, 3, 1)

        text_surface = self.text_font.render("Turns: ", True, (100, 130, 180))
        number_surface = self.number_font.render(
            str(self.turn_c), True, (100, 130, 180)
        )

        text_rect = text_surface.get_rect(center=(180 / 2, 100 / 3))
        number_rect = number_surface.get_rect(center=(180 / 2,
                                                      100 / 2 + 100 * 0.1))

        self.screen.blit(text_surface, text_rect)
        self.screen.blit(number_surface, number_rect)
