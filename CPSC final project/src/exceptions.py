# Making custom exception classes for the project

class SabermetricsError(Exception):
    """Base class for exceptions in this module"""
    pass

class InvalidStatError(SabermetricsError, ValueError):
    """Exception raised for invalid statistical values"""
    def __init__(self, message: str, value = None) -> None:
        self.message = message
        self.value = value
        super().__init__(self.message)
    
