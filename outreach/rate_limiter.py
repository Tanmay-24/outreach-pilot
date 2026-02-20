import json
from datetime import date
from config.settings import DAILY_SEND_LIMIT, COUNTER_FILE

class RateLimiter:
    def __init__(self):
        self.today = str(date.today())
        self.data = self._load()

    def _load(self):
        if COUNTER_FILE.exists():
            return json.loads(COUNTER_FILE.read_text())
        return {}

    def _save(self):
        COUNTER_FILE.write_text(json.dumps(self.data))

    def can_send(self) -> bool:
        return self.data.get(self.today, 0) < DAILY_SEND_LIMIT

    def increment(self):
        self.data[self.today] = self.data.get(self.today, 0) + 1
        self._save()