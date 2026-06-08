from exceptions import (
    DuplicateConnection,
    DuplicateValueError,
    FileError,
    InvalidFormatError,
    InvalidValueError,
    KeywordError,
    OrderError,
)
from functools import partial
from models.zone import Zone
from models.parsed_map import ParsedMap
from models.connection import Connection
from typing import Dict, Callable


class Map_parser:
    def __init__(self, file_path: str) -> None:
        self.file_path: str = file_path
        self.lines_counter: int = 0
        self.fixed_keywords: Dict[str:Callable] = {
            "nb_drones": self.check_drone_count,
            "start_hub": partial(self.validate_hubs, hub_type="start_hub"),
            "end_hub": partial(self.validate_hubs, hub_type="end_hub"),
            "hub": partial(self.validate_hubs, hub_type="hub"),
            "connection": self.validate_connections,
        }
        self.zone_names = []
        self.coordinates = []
        self.data = {"nb_drones": -1, "hubs": [], "connections": []}

    def extract_data(self) -> None:
        try:
            with open(self.file_path, "r") as file:
                line: str = file.readline()
                while line:
                    self.lines_counter += 1
                    is_False = line.strip().startswith("#")
                    if is_False is False and line.strip() != "":
                        self.helper(line.strip())
                    line = file.readline()
        except FileNotFoundError:
            raise FileError("File not found")
        except PermissionError:
            raise FileError("You don't have permission to access this file")

    def helper(self, line: str) -> None:
        splited_line = [s.strip() for s in line.split(":")]
        if len(splited_line) != 2:
            raise InvalidFormatError(
                self.lines_counter,
                "Invalid format. Expected: <keyword>: <data>"
            )
        if splited_line[0].lower() not in self.fixed_keywords.keys():
            raise KeywordError(
                self.lines_counter,
                f"'{splited_line[0]}' is not a valid keyword!"
            )
        splited_line[0] = splited_line[0].lower()
        self.fixed_keywords[splited_line[0]](data=splited_line[1])

    def check_drone_count(self, data: int) -> None:
        try:
            if self.data["nb_drones"] != -1:
                raise DuplicateValueError(
                    self.lines_counter, "Drone count has already been set"
                )
            drone_count = int(data)
            if drone_count <= 0:
                raise InvalidValueError(
                    self.lines_counter,
                    "Drone count must be a positive integer"
                )
            self.data["nb_drones"] = drone_count
        except ValueError:
            raise InvalidValueError(self.lines_counter,
                                    f"Invalid drone count '{data}'")
        except (InvalidValueError, DuplicateValueError) as e:
            raise e

    def validate_hubs(self, hub_type: str, data: str) -> None:
        invalidFormat = InvalidFormatError(
            self.lines_counter,
            "Expected format: 'hub: <name> <x> <y> [metadata]'"
        )
        is_not_hub = False if hub_type == "hub" else True
        optional_data = ""
        if self.data["nb_drones"] == -1:
            raise OrderError(self.lines_counter)
        if is_not_hub:
            if hub_type in self.data.keys():
                raise DuplicateValueError(
                    self.lines_counter, f"{hub_type} has already been set"
                )
        if "[" in data:
            data = data.split("[")
            if len(data) > 2 or "]" not in data[1]:
                raise invalidFormat
            if len(data) == 2:
                if "]" not in data[1]:
                    raise invalidFormat
                optional_data = data[1].strip().replace("]", "")
        if isinstance(data, str):
            mandatory_data = data.strip().split()
        else:
            mandatory_data = data[0].strip().split()
        if len(mandatory_data) != 3:
            raise invalidFormat
        hub = self.validate_mandatory_data(mandatory_data)
        hub["hub_type"] = hub_type
        hub = self.validate_optional_data(hub, optional_data)
        self.data["hubs"].append(hub)

    def validate_mandatory_data(self, mandatory_data):
        dashes_spaces = ["—", "–", "-"]
        name, x, y = mandatory_data
        if len(name) != len([c for c in name if c not in dashes_spaces]):
            raise InvalidValueError(
                self.lines_counter,
                "Zone names may only contain letters and numbers."
            )
        if name.lower() in self.zone_names:
            raise InvalidValueError(
                self.lines_counter,
                f"Zone must have a unique name. '{name}' already exists.",
            )
        try:
            x = int(x)
        except ValueError:
            raise InvalidValueError(
                self.lines_counter,
                f"X value must be a valid integer, found '{x}'"
            )
        try:
            y = int(y)
        except ValueError:
            raise InvalidValueError(
                self.lines_counter,
                f"Y value must be a valid integer, found '{y}'"
            )
        if [x, y] in self.coordinates:
            raise DuplicateValueError(
                self.lines_counter,
                f"Coordinates X={x}, Y={y} are already in use"
            )
        hub = {
            "name": name,
            "x": x,
            "y": y,
        }
        self.zone_names.append(name.lower())
        self.coordinates.append([x, y])
        return hub

    def validate_optional_data(self, hub_infos, optional_data):
        hub_infos["zone_type"] = "normal"
        hub_infos["color"] = "none"
        hub_infos["max_drones"] = 1
        if optional_data == "":
            return hub_infos
        dashes_spaces = ["—", "–", "-"]
        zone_types = ["normal", "blocked", "restricted", "priority"]
        meta_data_keywords = ["zone", "color", "max_drones"]
        if optional_data != "":
            optional_data = [
                d
                for data in optional_data.split()
                for d in data.split("=") if d != ""
            ]
            if len(optional_data) % 2 != 0 or len(optional_data) > 6:
                raise InvalidFormatError(
                    self.lines_counter,
                    "Metadata blocks must follow this format"
                    "(e.g., [zone=normal color=lilac])",
                )
            for keyword in optional_data[::2]:
                if keyword.lower() not in meta_data_keywords:
                    raise KeywordError(
                        self.lines_counter,
                        f"'{keyword}' not a valid keyword . make sure to use "
                        f"the following {meta_data_keywords}",
                    )
                keyword_index = -1
                if keyword.lower() == "color":
                    keyword_index = optional_data.index(keyword) + 1
                    color = optional_data[keyword_index]
                    lcolor = len([c for c in color if c not in dashes_spaces])
                    if len(color) != lcolor:
                        raise InvalidValueError(
                            self.lines_counter,
                            f"Colors should be one single word. '{color}' is "
                            "not a sigle word",
                        )
                    hub_infos["color"] = color
                if keyword.lower() == "max_drones":
                    keyword_index = optional_data.index(keyword) + 1
                    try:
                        max_drones = int(optional_data[keyword_index])
                        if max_drones <= 0:
                            raise ValueError
                        hub_infos["max_drones"] = max_drones
                    except ValueError:
                        raise InvalidValueError(
                            self.lines_counter,
                            "Capacity value must be positive integers. "
                            f"Found: '{optional_data[keyword_index]}'",
                        )
                if keyword.lower() == "zone":
                    keyword_index = optional_data.index(keyword) + 1
                    type = optional_data[keyword_index].lower()
                    if type not in zone_types:
                        raise InvalidValueError(
                            self.lines_counter,
                            f"'{optional_data[keyword_index]}' is not a"
                            "valid zone type . make sure to use "
                            f"the following {zone_types}",
                        )
                    hub_infos["zone_type"] = type
        return hub_infos

    def validate_connections(self, data):
        invalidFormat = InvalidFormatError(
            self.lines_counter,
            "Expected format: 'connection: hub_name1-hub_name2 "
            "[max_link_capacity=<number>]'",
        )
        connection = {"zone1": "", "zone2": "", "max_link_capacity": -1}
        if self.data["nb_drones"] == -1:
            raise OrderError(self.lines_counter)
        data = data.split("[")
        if len(data) > 2:
            raise invalidFormat
        mandatory_data = [d.strip() for d in data[0].strip().split("-")]
        if len(mandatory_data) != 2:
            raise invalidFormat
        for zone in mandatory_data:
            if zone.lower() not in self.zone_names:
                raise InvalidValueError(
                    self.lines_counter, f"'{zone}' zone is not defined"
                )
        zone1, zone2 = mandatory_data
        z1 = zone1.lower()
        z2 = zone2.lower()

        is_found = sum(
            1
            for d in self.data["connections"]
            if {d["zone1"].lower(), d["zone2"].lower()} == {z1, z2}
        )
        if is_found != 0:
            raise DuplicateConnection(
                self.lines_counter, f"'{zone1}-{zone2}' already exists"
            )
        connection["zone1"] = zone1
        connection["zone2"] = zone2
        optional_data = ""
        if len(data) == 2:
            if "]" not in data[1]:
                raise invalidFormat
            optional_data = data[1].strip().replace("]", "")
        if optional_data != "":
            optional_data = [
                d
                for data in optional_data.split()
                for d in data.split("=") if d != ""
            ]
            if len(optional_data) != 2:
                raise InvalidFormatError(
                    self.lines_counter,
                    "metadata should be at this format"
                    "[max_link_capacity=<number>]",
                )
            if optional_data[0].lower() != "max_link_capacity":
                raise KeywordError(
                    self.lines_counter,
                    f"'{optional_data[0]}' is not a valid keyword."
                    "use only max_link_capacity",
                )
            try:
                link_capacity = int(optional_data[1])
                if link_capacity <= 0:
                    raise ValueError
                connection["max_link_capacity"] = link_capacity
            except ValueError:
                raise InvalidValueError(
                    self.lines_counter,
                    "Capacity value must be positive integers."
                    f"Found: '{optional_data[1]}'",
                )
        self.data["connections"].append(connection)

    def parse_map(self) -> ParsedMap:
        self.extract_data()
        parsed_map = ParsedMap(self.data["nb_drones"])
        for hub in self.data["hubs"]:
            zone = Zone(
                hub["name"],
                hub["x"],
                hub["y"],
                hub["color"],
                hub["zone_type"],
                hub["max_drones"],
                hub["hub_type"],
            )
            parsed_map.add_zones(zone)
        for connection in self.data["connections"]:
            if connection["max_link_capacity"] == -1:
                connection["max_link_capacity"] = 1
            link = Connection(
                connection["zone1"],
                connection["zone2"],
                connection["max_link_capacity"],
            )
            parsed_map.add_connection(link)
        return parsed_map
