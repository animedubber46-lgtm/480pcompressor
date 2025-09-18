import os

# Set these as environment variables on Heroku (or fill them here for local testing)
API_ID = int(os.environ.get("API_ID", "123456"))  # replace with your API ID
API_HASH = os.environ.get("API_HASH", "your_api_hash")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "")

# String session for userbot (required to handle large uploads/downloads)
STRING_SESSION = os.environ.get("STRING_SESSION", "")

# MongoDB URI (for logging and job storage)
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017")

# Optional
OWNER_ID = int(os.environ.get("OWNER_ID", 0))
LOG_CHANNEL = int(os.environ.get("LOG_CHANNEL", 0))  # channel id for logs (optional)

# Temp paths
TMP_DOWNLOAD_DIR = os.environ.get("TMP_DOWNLOAD_DIR", "/tmp")

# Limits and settings
MAX_UPLOAD_SIZE_BYTES = int(os.environ.get("MAX_UPLOAD_SIZE_BYTES", 1800 * 1024 * 1024))  # 1.8 GB
FFMPEG_BIN = os.environ.get("FFMPEG_BIN", "ffmpeg")

# Compression settings
CRF = int(os.environ.get("CRF", 28))  # quality: lower = better
PRESET = os.environ.get("PRESET", "medium")

# Keep logs
VERBOSE = os.environ.get("VERBOSE", "True").lower() in ("1", "true", "yes")
