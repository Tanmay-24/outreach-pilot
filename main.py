import time
from config.settings import CHECK_INTERVAL_SECONDS, EMAIL_PROVIDER
from outreach.logger import setup_logger, log_info
from outreach.sheet_client import SheetClient
from outreach.template_engine import TemplateEngine
from outreach.email_service import EmailService
from outreach.gmail_service import GmailService
from outreach.rate_limiter import RateLimiter
from outreach.scheduler import should_send
from datetime import datetime

def main():
    setup_logger()
    log_info("Outreach Pilot started.")
    print(f"[{datetime.now()}] 🚀 Starting Outreach Pilot...")

    sheet = SheetClient()
    template = TemplateEngine()
    email_service = GmailService() if EMAIL_PROVIDER == "gmail" else EmailService()
    limiter = RateLimiter()

    print(f"Email provider: {EMAIL_PROVIDER}")

    while True:
        rows = sheet.get_rows()

        print(f"Checking {len(rows)} rows for pending sends...")
        for i, row in enumerate(rows):
            status = row.get("Status", "").strip()
            if status != "PENDING":
                continue

            if not limiter.can_send():
                print("Daily send limit reached — pausing sends for this run.")
                log_info("Daily send limit reached.")
                break

            timestamp = row.get("Timestamp", "")
            if not timestamp:
                print(f"Row {i+2}: Timestamp empty — treating as ready to send.")

            try:
                if not should_send(timestamp):
                    print(f"Row {i+2}: not ready to send yet (timestamp: {timestamp}).")
                    continue
            except Exception as exc:
                print(f"Row {i+2}: invalid timestamp '{timestamp}', skipping. Error: {exc}")
                continue

            subject = template.generate_subject(row.get("Company", ""))
            print(f"Row {i+2}: preparing to send to {row.get('Email')} — subject: {subject}")
            if EMAIL_PROVIDER == "gmail":
                body = template.generate_body(row.get("Name", ""), row.get("Company", ""))
            else:
                body = template.generate_body_plain(row.get("Name", ""), row.get("Company", ""))

            sent = email_service.send(row.get("Email"), subject, body, dry_run=False)
            if sent:
                sheet.mark_as_sent(i + 2, dry_run=False)
                limiter.increment()
            else:
                print(f"Row {i+2}: send failed; leaving row as PENDING for retry.")

        time.sleep(CHECK_INTERVAL_SECONDS)
    
if __name__ == "__main__":
    main()