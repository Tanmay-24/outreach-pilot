# outreach-pilot

Automated cold-outreach email system powered by Google Sheets, Gmail/Outlook, and smart scheduling.

Uses a Google Sheet as a lightweight CRM — add a row, and outreach-pilot sends a personalized email with rate limiting, randomized delays, and IST business-hours scheduling. No bulk spam; just controlled, professional outreach.

## Architecture

```
Google Sheet (CRM)
       │
       ▼
  ┌─────────┐     ┌──────────────────┐     ┌───────────────┐
  │  Poller  │────▶│ Template Engine   │────▶│ Email Service │──▶ Recipient
  │ (main)   │     │ (subject + body)  │     │ (Gmail/MSAL)  │
  └─────────┘     └──────────────────┘     └───────────────┘
       │                                          │
       ▼                                          ▼
  Rate Limiter                              IST Scheduler
  (daily cap + delays)                    (business hours only)
```

## Features

- **Dual email provider** — Gmail (OAuth) or Outlook (MSAL), switchable via env var
- **Rate limiting** — configurable daily cap with randomized inter-email delays
- **IST scheduling** — only sends during Indian business hours
- **Google Sheets integration** — reads rows, marks sent, tracks status
- **Subject rotation** — cycles through subjects from `data/subjects.txt`
- **Resume link** — auto-appends a hosted resume link to every email
- **macOS auto-start** — optional LaunchAgent for run-on-login
- **Zero-spam design** — plain text, rate-limited, human-like sending patterns

## Quick Start

```bash
git clone https://github.com/Tanmay-24/outreach-pilot.git
cd outreach-pilot
bash scripts/setup.sh
```

The setup script walks you through everything: installing `uv`, syncing dependencies, configuring `.env`, setting up Google credentials, running Gmail OAuth, and optionally installing the macOS LaunchAgent.

## Manual Setup

If you prefer to set things up yourself:

```bash
# 1. Install uv (if you don't have it)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Install dependencies
uv sync

# 3. Configure environment
cp .env.example .env
# Edit .env with your values

# 4. Add Google Sheets service account key
# Save as google_creds.json in project root
# Share your Google Sheet with the service account email

# 5. Add Gmail OAuth credentials (if using Gmail)
# Save as credentials.json in project root
# Run once to cache token:
uv run python -c "from outreach.gmail_auth import GmailAuth; GmailAuth()"

# 6. Run
uv run python main.py
```

## Configuration

All settings live in `.env` (see `.env.example`):

| Variable | Default | Description |
|---|---|---|
| `EMAIL_PROVIDER` | `gmail` | `gmail` or `outlook` |
| `SHEET_NAME` | `Job Outreach` | Name of the Google Sheet tab |
| `RESUME_LINK` | — | Public URL to your resume (appended to emails) |
| `DAILY_SEND_LIMIT` | `25` | Max emails per day |
| `MIN_DELAY_MINUTES` | `10` | Min delay between emails |
| `MAX_DELAY_MINUTES` | `15` | Max delay between emails |
| `CHECK_INTERVAL_SECONDS` | `300` | Polling interval (seconds) |
| `CLIENT_ID` | — | Azure app client ID (Outlook only) |
| `TENANT_ID` | `common` | Azure tenant (Outlook only) |

## Project Structure

```
outreach-pilot/
├── main.py                  # Entry point — poll loop
├── config/
│   └── settings.py          # All configuration (env + defaults)
├── outreach/
│   ├── sheet_client.py      # Google Sheets read/write
│   ├── template_engine.py   # Email subject + body generation
│   ├── email_service.py     # Outlook sender (MSAL)
│   ├── gmail_service.py     # Gmail sender (OAuth)
│   ├── gmail_auth.py        # Gmail OAuth flow + token cache
│   ├── graph_auth.py        # Microsoft Graph auth
│   ├── rate_limiter.py      # Daily cap + delay enforcement
│   ├── scheduler.py         # IST business-hours gate
│   └── logger.py            # File logging
├── data/
│   └── subjects.txt         # Subject line rotation pool
├── launch/
│   └── com.outreach-pilot.plist.template  # macOS LaunchAgent
├── scripts/
│   └── setup.sh             # One-command guided setup
├── startup.sh               # LaunchAgent entry script
├── .env.example             # Environment variable template
├── pyproject.toml           # Project metadata + dependencies
└── LICENSE                  # MIT
```

## License

MIT — see [LICENSE](LICENSE).
