import gspread
from google.oauth2.service_account import Credentials
from config.settings import GOOGLE_CREDS_FILE, SHEET_NAME
from datetime import datetime
from zoneinfo import ZoneInfo

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

IST = ZoneInfo("Asia/Kolkata")


class SheetClient:
    def __init__(self):
        creds = Credentials.from_service_account_file(
            GOOGLE_CREDS_FILE,
            scopes=SCOPES
        )
        self.client = gspread.authorize(creds)
        self.sheet = self.client.open(SHEET_NAME).sheet1

    def get_rows(self):
        print("Fetching rows from Google Sheet...")
        records = self.sheet.get_all_records()
        print(f"Total rows fetched: {len(records)}")
        if records:
            print(f"Sample row: {records[0]}")
        else:
            print("No rows found in sheet.")
        return records

    def mark_as_sent(self, row_index: int, dry_run: bool = False, write_timestamp: bool = True):
        if dry_run:
            print(f"Dry-run: would mark row {row_index} as SENT (skipping actual sheet write).")
            return

        print(f"Marking row {row_index} as SENT in sheet.")
        # Update Status column (col 5)
        self.sheet.update_cell(row_index, 5, "SENT")

        # Optionally write the Timestamp column (col 4) with IST now
        if write_timestamp:
            try:
                now = datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S")
                self.sheet.update_cell(row_index, 4, now)
                print(f"Updated timestamp for row {row_index}: {now}")
            except Exception as exc:
                print(f"Failed to write timestamp for row {row_index}: {exc}")