DB_CONNECTION_STRING = (
    'Driver={ODBC Driver 17 for SQL Server};'
    'Server=tcp:****.database.windows.net,1433;'
    'Database=****;'
    'Uid=****;'
    'Pwd=****;'
    'Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
)

AZURE_CONNECTION_STRING = (
    'DefaultEndpointsProtocol=https;'
    'AccountName=****;'
    'AccountKey=****;'
    'EndpointSuffix=core.windows.net'
)
AZURE_CONTAINER_NAME = 'imagenes'

MODEL_PATH = 'model/best.pt'
CAPTURES_DIR = 'capturas'
RESULTS_DIR = 'resultado'

# UI constants (can be moved to utils/constants.py)
WINDOW_WIDTH = 340
WINDOW_HEIGHT = 620