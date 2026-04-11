
class ArgumentsError(Exception):
    def __init__(self, line, message):
        message = f"❌ Arguments Error on line {line}: " + message
        super().__init__(message)

class FileError(Exception):
    def __init__(self, line, message):
        message = f"❌ File Error on line {line}: " + message
        super().__init__(message)

class KeywordError(Exception):
    def __init__(self, line, message):
        message = f"❌ Keyword Error on line {line}: " + message
        super().__init__(message)

class IntegerError(Exception):
    def __init__(self, line, message):
        message = f"❌ Value Error on line {line}: " + message
        super().__init__(message)

class DuplicateValueError(Exception):
    def __init__(self, line, message):
        message = f"❌ Duplicate Value Error on line {line}: " + message
        super().__init__(message)

class OrderError(Exception):
    def __init__(self, line):
        message = f"❌ Order Error on line {line}: First line must define the number of drones" 
        super().__init__(message)