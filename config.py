import os

# ENV variables are recommended for deployment flexibility
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
TESSERACT_CMD = os.getenv("TESSERACT_CMD", "/usr/bin/tesseract")  # Adjust path if different in your Docker image
APP_NAME = "SnapNScrape"
