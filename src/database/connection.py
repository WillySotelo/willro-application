import pyodbc
from src.config.settings import DB_CONNECTION_STRING

def get_connection() -> pyodbc:
    """
    Return a new connection to the SQL Server database.
    """
    return pyodbc.connect(DB_CONNECTION_STRING)