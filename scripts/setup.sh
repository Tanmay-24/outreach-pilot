#!/usr/bin/env bash
set -euo pipefail

# ── Outreach Pilot — Guided Setup ──────────────────────
# Run once after cloning: bash scripts/setup.sh

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PROJECT_DIR"

green()  { printf '\033[1;32m%s\033[0m\n' "$1"; }
yellow() { printf '\033[1;33m%s\033[0m\n' "$1"; }
red()    { printf '\033[1;31m%s\033[0m\n' "$1"; }
bold()   { printf '\033[1m%s\033[0m\n' "$1"; }

step=0
step() { step=$((step + 1)); echo; bold "[$step] $1"; }

# ── 1. Check for uv ────────────────────────────────────
step "Checking for uv..."
if command -v uv &>/dev/null; then
  green "✓ uv found: $(uv --version)"
else
  yellow "uv not found. Installing..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
  green "✓ uv installed: $(uv --version)"
fi

# ── 2. Install dependencies ────────────────────────────
step "Installing dependencies with uv..."
uv sync
green "✓ Dependencies installed."

# ── 3. Environment file ────────────────────────────────
step "Setting up .env..."
if [ -f .env ]; then
  yellow ".env already exists — skipping copy."
  echo "  Review it at: $PROJECT_DIR/.env"
else
  cp .env.example .env
  green "✓ Created .env from .env.example"
  yellow "→ Open .env and fill in your values (especially RESUME_LINK)."
  read -rp "  Press Enter when you've reviewed .env... "
fi

# ── 4. Google Sheets credentials ───────────────────────
step "Checking Google Sheets credentials..."
if [ -f google_creds.json ]; then
  green "✓ google_creds.json found."
else
  red "✗ google_creds.json not found."
  echo
  bold "To create a Google service account:"
  echo "  1. Go to https://console.cloud.google.com/apis/credentials"
  echo "  2. Create a Service Account → download the JSON key"
  echo "  3. Save it as: $PROJECT_DIR/google_creds.json"
  echo "  4. Enable the Google Sheets API in your project"
  echo "  5. Share your Google Sheet with the service account email"
  echo
  yellow "→ You can continue setup and add this file later."
  read -rp "  Press Enter to continue... "
fi

# ── 5. Gmail OAuth credentials ─────────────────────────
step "Checking Gmail OAuth credentials..."
if [ -f credentials.json ] || [ -f "$HOME/credentials.json" ]; then
  green "✓ credentials.json found."
else
  red "✗ credentials.json not found."
  echo
  bold "To create Gmail OAuth credentials:"
  echo "  1. Go to https://console.cloud.google.com/apis/credentials"
  echo "  2. Create an OAuth 2.0 Client ID (Desktop app)"
  echo "  3. Download the JSON and save it as:"
  echo "     $PROJECT_DIR/credentials.json"
  echo "  4. Enable the Gmail API in your project"
  echo
  yellow "→ You can continue setup and add this file later."
  read -rp "  Press Enter to continue... "
fi

# ── 6. Gmail OAuth token flow ──────────────────────────
step "Gmail OAuth token..."
if [ -f gmail_token.json ]; then
  green "✓ Gmail token already cached."
elif [ -f credentials.json ] || [ -f "$HOME/credentials.json" ]; then
  echo "  Running OAuth flow (this will open your browser)..."
  uv run python -c "from outreach.gmail_auth import GmailAuth; GmailAuth()"
  green "✓ Gmail token cached."
else
  yellow "⏭ Skipping OAuth flow — add credentials.json first."
fi

# ── 7. LaunchAgent (auto-start on login) ───────────────
step "Auto-start on login (macOS LaunchAgent)?"
read -rp "  Install LaunchAgent so outreach-pilot runs on login? (y/n) " autostart
if [[ "$autostart" =~ ^[Yy]$ ]]; then
  PLIST_SRC="$PROJECT_DIR/launch/com.outreach-pilot.plist.template"
  PLIST_DST="$PROJECT_DIR/launch/com.outreach-pilot.plist"
  PLIST_LINK="$HOME/Library/LaunchAgents/com.outreach-pilot.plist"

  sed "s|__PROJECT_DIR__|$PROJECT_DIR|g" "$PLIST_SRC" > "$PLIST_DST"

  mkdir -p "$HOME/Library/LaunchAgents"
  ln -sf "$PLIST_DST" "$PLIST_LINK"
  launchctl load -w "$PLIST_LINK" 2>/dev/null || true

  green "✓ LaunchAgent installed and loaded."
  echo "  Plist: $PLIST_DST"
  echo "  Symlink: $PLIST_LINK"
else
  echo "  Skipped. You can run manually: uv run python main.py"
fi

# ── Done ────────────────────────────────────────────────
echo
bold "════════════════════════════════════════════"
green "  Setup complete!"
bold "════════════════════════════════════════════"
echo
echo "  Run manually:  uv run python main.py"
echo "  Or if you installed the LaunchAgent, it starts on login."
echo
