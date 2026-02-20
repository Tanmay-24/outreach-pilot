from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

# Google Sheet
GOOGLE_CREDS_FILE = BASE_DIR / "google_creds.json"
SHEET_NAME = os.getenv("SHEET_NAME", "Job Outreach")

# Email Provider: "outlook" or "gmail"
EMAIL_PROVIDER = os.getenv("EMAIL_PROVIDER", "gmail")

# Sending Safety Rules
MIN_DELAY_MINUTES = int(os.getenv("MIN_DELAY_MINUTES", "10"))
MAX_DELAY_MINUTES = int(os.getenv("MAX_DELAY_MINUTES", "15"))
DAILY_SEND_LIMIT = int(os.getenv("DAILY_SEND_LIMIT", "25"))

# Polling
CHECK_INTERVAL_SECONDS = int(os.getenv("CHECK_INTERVAL_SECONDS", "300"))

# Logging
LOG_FILE = BASE_DIR / "outreach.log"
COUNTER_FILE = BASE_DIR / "daily_counter.json"

# Resume
RESUME_LINK = os.getenv(
    "RESUME_LINK",
    "https://drive.google.com/file/d/1gK4L2lks2JmH4P7nFbCKDSYMutOwRXYm/view?usp=sharing",
)