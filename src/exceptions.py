
class ArgumentsError(Exception):
    def __init__(self, message):
        message = "❌ Arguments Error: " + message
        super().__init__(message)

class FileError(Exception):
    def __init__(self, message):
        message = "❌ File Error: " + message
        super().__init__(message)