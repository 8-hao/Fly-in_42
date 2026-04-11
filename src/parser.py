from exceptions import FileError

class Map_parser():
    def __init__(self, file_path):
        self.file_path = file_path
        self.lines_counter = 0
        self.extract_data()

    def extract_data(self):
        try:
            with open(self.file_path, "r") as file:
                line = file.readline()
                while line:
                    self.lines_counter += 1
                    if line.strip().startswith("#") is False and line.strip() != "":
                        self.helper(line)
                    line = file.readline()
        except FileNotFoundError:
            raise FileError("File not found")
        except PermissionError:
            raise FileError("You don't have permission to access this file")

    def helper(self, line):
        print(self.lines_counter, ": ",line)