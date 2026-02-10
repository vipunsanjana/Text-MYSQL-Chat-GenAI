import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(override=True)

# Database configuration and API keys
DB_HOST = os.getenv('DB_HOST')
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_NAME = os.getenv('DB_NAME')
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Logger level (default = INFO)
LOGGING_LEVEL = os.getenv("LOGGING_LEVEL", "INFO").upper()

# List of required environment variables
required_vars = [
    "DB_HOST",
    "DB_USER",
    
    "DB_NAME",
    "GEMINI_API_KEY",
]

# Check for missing variables
missing_vars = [var for var in required_vars if not os.getenv(var)]
if missing_vars:
    raise ValueError(
        f"Missing required environment variables: {', '.join(missing_vars)}"
    )
