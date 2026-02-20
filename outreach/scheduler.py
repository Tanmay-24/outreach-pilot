import random
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from config.settings import MIN_DELAY_MINUTES, MAX_DELAY_MINUTES

IST = ZoneInfo("Asia/Kolkata")

def within_sending_window() -> bool:
    now = datetime.now(IST)
    return 8 <= now.hour < 17

def should_send(timestamp_str: str) -> bool:
    # If there's no prior timestamp (empty string), treat as ready to send.
    if not timestamp_str:
        return True

    timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
    timestamp = timestamp.replace(tzinfo=IST)

    delay = random.randint(MIN_DELAY_MINUTES, MAX_DELAY_MINUTES)

    now = datetime.now(IST)

    if not within_sending_window():
        return False

    return now - timestamp > timedelta(minutes=delay)