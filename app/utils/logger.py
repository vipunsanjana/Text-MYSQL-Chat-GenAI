import logging
import os

# Create logs folder if not exists
if not os.path.exists("logs"):
    os.makedirs("logs")

# Configure logger
logging.basicConfig(
    filename="logs/app.log",
    filemode="a",  # append mode
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# Function to get logger
def get_logger(name=None):
    return logging.getLogger(name) if name else logging.getLogger()
