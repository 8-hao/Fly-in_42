class FlyinErrors(Exception):
    pass


class ArgumentsError(FlyinErrors):
    """Exception raised for argument errors."""

    def __init__(self, message: str) -> None:
        message = "❌ Arguments Error: " + message
        super().__init__(message)


class FileError(FlyinErrors):
    """Exception raised for file errors."""

    def __init__(self, message: str) -> None:
        message = "❌ File Error: " + message
        super().__init__(message)


class KeywordError(FlyinErrors):
    """Exception raised for keyword errors."""

    def __init__(self, line: int, message: str) -> None:
        message = f"❌ Keyword Error on line {line}: " + message
        super().__init__(message)


class DuplicateValueError(FlyinErrors):
    """Exception raised for duplicate value errors."""

    def __init__(self, line: int, message: str) -> None:
        message = f"❌ Duplicate Value Error on line {line}: " + message
        super().__init__(message)


class OrderError(FlyinErrors):
    """Exception raised for order errors."""

    def __init__(self, line: int) -> None:
        message = (
            f"❌ OrderError on line {line}: "
            "First line must define the number of drones"
        )
        super().__init__(message)


class InvalidFormatError(FlyinErrors):
    """Exception raised for invalid format errors."""

    def __init__(self, line: int, message: str) -> None:
        message = f"❌ Invalid Format Error on line {line}: " + message
        super().__init__(message)


class InvalidValueError(FlyinErrors):
    """Exception raised for invalid value errors."""

    def __init__(self, line: int, message: str) -> None:
        message = f"❌ Invalid value Error on line {line}: " + message
        super().__init__(message)


class DuplicateConnection(FlyinErrors):
    """Exception raised for duplicate connection errors."""

    def __init__(self, line: int, message: str) -> None:
        message = (
            f"❌ Duplicate connection detected on line {line}: {message}"
        )
        super().__init__(message)


class ConnectionError(FlyinErrors):
    """Exception raised when connection doesn't link start and end zones."""

    def __init__(self) -> None:
        message = (
            "❌ The connection doesn't connect the start and the end zones"
        )
        super().__init__(message)
