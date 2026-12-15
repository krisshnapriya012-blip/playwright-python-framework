
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Application URL
BASE_URL = os.getenv("BASE_URL")

# Browser configuration
BROWSER = "chromium"
HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"

# Default timeout in milliseconds
DEFAULT_TIMEOUT = 10000
