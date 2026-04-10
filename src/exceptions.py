
class ArgumentsError(Exception):
    def __init__(self, message):
        message = "❌ Error: " + message
        super().__init__(message)