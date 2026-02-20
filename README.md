# outreach-pilot
A clean, rate-limited personal job outreach automation system built with Python. Uses Google Sheets as a lightweight CRM and safely schedules plain-text email outreach with daily limits and randomized delays to avoid spam flags.

outreach-pilot is a modular, production-style Python system designed to automate professional job outreach safely and responsibly.

It connects to a Google Sheet used as a lightweight CRM, monitors new entries, and sends plain-text outreach emails with strict rate limiting and randomized delays to avoid triggering email provider spam detection.

This project is intentionally designed for:

Personal job outreach

Controlled sending (max 20–30 per day)

Randomized delay (10–15 minutes)

Plain text email only

Subject rotation to avoid repetition

Clean architecture and modular design

macOS auto-start support via LaunchAgent

No blasting, no bulk spam behavior