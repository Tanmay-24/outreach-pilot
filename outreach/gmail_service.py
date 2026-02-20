import base64
from email.mime.text import MIMEText
from googleapiclient.discovery import build
from outreach.gmail_auth import GmailAuth
from outreach.logger import log_info, log_error


class GmailService:
    def __init__(self):
        auth = GmailAuth()
        self.service = build("gmail", "v1", credentials=auth.get_credentials())

    def send(self, to_email: str, subject: str, body: str, dry_run: bool = False) -> bool:
        """Send an email via Gmail API."""
        if dry_run:
            print(f"Dry-run: would send email to {to_email} with subject '{subject}'")
            log_info(f"Dry-run email to {to_email}")
            return True

        try:
            mime_msg = MIMEText(body, "html", "utf-8")
            mime_msg["To"] = to_email
            mime_msg["Subject"] = subject

            raw = base64.urlsafe_b64encode(mime_msg.as_bytes()).decode("ascii")

            self.service.users().messages().send(
                userId="me",
                body={"raw": raw},
            ).execute()

            print(f"Email sent to {to_email} (Gmail)")
            log_info(f"Email sent to {to_email} via Gmail")
            return True
        except Exception as exc:
            print(f"Exception sending email to {to_email}: {exc}")
            log_error(f"Exception sending email to {to_email} via Gmail: {exc}")
            return False
