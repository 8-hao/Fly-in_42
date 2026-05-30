class FlyinErrors(Exception): ...


class ArgumentsError(FlyinErrors):
    def __init__(self, message):
        message = f"❌ Arguments Error: " + message
        super().__init__(message)


class FileError(FlyinErrors):
    def __init__(self, message):
        message = f"❌ File Error: " + message
        super().__init__(message)


class KeywordError(FlyinErrors):
    def __init__(self, line, message):
        message = f"❌ Keyword Error on line {line}: " + message
        super().__init__(message)


class DuplicateValueError(FlyinErrors):
    def __init__(self, line, message):
        message = f"❌ Duplicate Value Error on line {line}: " + message
        super().__init__(message)


class OrderError(FlyinErrors):
    def __init__(self, line):
        message = (
            f"❌ OrderError on line {line}: First line must define the number of drones"
        )
        super().__init__(message)


class InvalidFormatError(FlyinErrors):
    def __init__(self, line, message):
        message = f"❌ Invalid Format Error on line {line}: " + message
        super().__init__(message)


class InvalidValueError(FlyinErrors):
    def __init__(self, line, message):
        message = f"❌ Invalid value Error on line {line}: " + message
        super().__init__(message)


class DuplicateConnection(FlyinErrors):
    def __init__(self, line, message):
        message = f"❌ Duplicate connection detected on line {line}: {message}"
        super().__init__(message)


class ConnectionError(FlyinErrors):
    def __init__(self):
        message = f"❌ The connection doesn't connect the start and the end zones"
        super().__init__(message)
