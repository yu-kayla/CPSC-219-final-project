# Making custom exception classes for the project

class SabeermetricsError(Exception):
    """Base class for exceptions in this module"""
    pass

class InvalidStatError(SabeermetricsError, ValueError):
    """Exception raised for invalid statistical values4"""
    def __init__(self, message: str, value) -> None:
        self.message = message
        self.value = value
        super().__init__(self.message)
    
