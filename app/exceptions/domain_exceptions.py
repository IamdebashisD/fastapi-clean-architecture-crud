class DuplicateResourceError(Exception):
    """Raised when an operation attemps to create a duplicate database record."""
    def __init__(self, message: str, field: str, value: any):
        super().__init__(message)
        self.field = field
        self.value = value
    
class ResourceNotFoundError(Exception):
    """Raised when an operation attemps to access or modify a non-existent database record."""
    def __init__(self, message: str, resource_name: str, resource_id: any):
        super().__init__(message)
        self.resource_name = resource_name
        self.resource_id = resource_id
        
class BadRequestError(Exception):
    """Raised when incoming data or request parameters violate core domain business rules"""
    def __init__(self, message: str, error_code: str, details: dict = None):
        super().__init__(message)
        self.error_code = error_code
        self.details = details or {}
        