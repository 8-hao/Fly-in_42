from exceptions import FileError, KeywordError, IntegerError, DuplicateValueError, OrderError
from functools import partial
class Map_parser():
    def __init__(self, file_path):
        self.file_path = file_path
        self.lines_counter = 0
        self.fixed_keywords = {
            "nb_drones": self.check_drone_count,
            "start_hub": partial(self.validate_hubs, hub_type="start_hub"),
            "end_hub": partial(self.validate_hubs, hub_type="end_hub"),
            "hub": partial(self.validate_hubs, hub_type="hub"),
            "connection": self.extract_data
        }
        self.data = {
            "nb_drones": -1,
            "hubs": []
        }
        self.extract_data()

    def extract_data(self):
        try:
            with open(self.file_path, "r") as file:
                line = file.readline()
                while line:
                    self.lines_counter += 1
                    if line.strip().startswith("#") is False and line.strip() != "":
                        self.helper(line.strip())
                    line = file.readline()
        except FileNotFoundError:
            raise FileError(self.lines_counter, "File not found")
        except PermissionError:
            raise FileError(self.lines_counter, "You don't have permission to access this file")

    def helper(self, line):
        splited_line = [s.strip() for s in line.split(":")]
        if len(splited_line) != 2:
            raise KeywordError(self.lines_counter, "Invalid line format. Expected: <keyword>: <data>")
        if splited_line[0].lower() not in self.fixed_keywords.keys():
            raise KeywordError(self.lines_counter, f"{splited_line[0]} is not a valid keyword!")
        splited_line[0]=splited_line[0].lower()
        self.fixed_keywords[splited_line[0]](data=splited_line[1])
    
    def check_drone_count(self, data: int):
        try:
            if self.data["nb_drones"] != -1:
                raise DuplicateValueError(self.lines_counter, "Drone count has already been set")
            drone_count = int(data)
            if drone_count <= 0:
                raise IntegerError(self.lines_counter, f"Drone count must be a positive integer")
            self.data["nb_drones"] = drone_count
        except ValueError:
            raise IntegerError(self.lines_counter, f"Invalid drone count '{drone_count}'")
        except (IntegerError, DuplicateValueError) as e:
            raise e
            
    def validate_hubs(self, hub_type: str, data: str):
        if self.data["nb_drones"] == -1:
            raise OrderError(self.lines_counter)
        if hub_type != "hub":
            if hub_type in self.data.keys():
                raise DuplicateValueError(self.lines_counter, f"{hub_type} has already been set")
        data = data.split('[')            
        mandatory_data = data[0]
        print(data)
        self.data[hub_type] = "hillow"
