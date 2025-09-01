class DataLoadError(Exception):
    """Raised when there is an error loading CSV data."""
    pass

class DatabaseError(Exception):
    """Raised when there is a database operation error."""
    pass
