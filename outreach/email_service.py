import base64
from email.mime.text import MIMEText
import requests
from outreach.graph_auth import GraphAuth
from outreach.logger import log_info, log_error

GRAPH_ENDPOINT = "https://graph.microsoft.com/v1.0/me/sendMail"


class EmailService:
    def __init__(self):
        self.auth = GraphAuth()

    def send(self, to_email: str, subject: str, body: str, dry_run: bool = False) -> bool:
        """Send an email as a raw MIME message to bypass Exchange HTML processing."""
        if dry_run:
            print(f"Dry-run: would send email to {to_email} with subject '{subject}'")
            log_info(f"Dry-run email to {to_email}")
            return True

        try:
            token = self.auth.get_token()

            mime_msg = MIMEText(body, "plain", "utf-8")
            mime_msg["To"] = to_email
            mime_msg["Subject"] = subject

            mime_bytes = mime_msg.as_bytes()
            b64_message = base64.b64encode(mime_bytes).decode("ascii")

            headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "text/plain",
            }

            response = requests.post(
                GRAPH_ENDPOINT,
                headers=headers,
                data=b64_message,
                timeout=60,
            )

            if response.status_code == 202:
                print(f"Email sent to {to_email}")
                log_info(f"Email sent to {to_email}")
                return True
            else:
                print(f"Failed to send to {to_email}: {response.status_code}")
                log_error(f"Failed to send to {to_email}: {response.text}")
                return False
        except Exception as exc:
            print(f"Exception sending email to {to_email}: {exc}")
            log_error(f"Exception sending email to {to_email}: {exc}")
            return False
