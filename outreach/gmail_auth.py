"""Google OAuth for Gmail sending.

Uses the desktop OAuth client at ~/credentials.json.
On first run, opens a browser for consent. Token is cached in gmail_token.json.
"""
from pathlib import Path
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]
_PROJECT_CREDS = Path(__file__).resolve().parent.parent / "credentials.json"
CREDENTIALS_FILE = _PROJECT_CREDS if _PROJECT_CREDS.exists() else Path.home() / "credentials.json"
TOKEN_FILE = Path(__file__).resolve().parent.parent / "gmail_token.json"


class GmailAuth:
    def __init__(self):
        self.creds: Credentials | None = None
        self._load()

    def _load(self):
        if TOKEN_FILE.exists():
            self.creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE), SCOPES)
                self.creds = flow.run_local_server(port=0)
            TOKEN_FILE.write_text(self.creds.to_json())

    def get_credentials(self) -> Credentials:
        if not self.creds or not self.creds.valid:
            self._load()
        return self.creds
