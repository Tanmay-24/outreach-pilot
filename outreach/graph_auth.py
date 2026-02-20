import msal
import os
import json
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
TENANT_ID = os.getenv("TENANT_ID", "common")

AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPES = ["Mail.Send", "User.Read"]

TOKEN_CACHE_FILE = Path("token_cache.json")


class GraphAuth:
    def __init__(self, scopes: list[str] | None = None):
        self.cache = msal.SerializableTokenCache()

        if TOKEN_CACHE_FILE.exists():
            self.cache.deserialize(TOKEN_CACHE_FILE.read_text())

        self.app = msal.PublicClientApplication(
            CLIENT_ID,
            authority=AUTHORITY,
            token_cache=self.cache
        )

        # Use provided scopes or default
        self.scopes = scopes if scopes is not None else SCOPES

    def get_token(self):
        accounts = self.app.get_accounts()

        if accounts:
            result = self.app.acquire_token_silent(self.scopes, account=accounts[0])
            if result and "access_token" in result:
                return result["access_token"]

        flow = self.app.initiate_device_flow(scopes=self.scopes)

        if "user_code" not in flow:
            raise Exception(f"Device flow failed: {flow}")

        print(flow["message"])

        result = self.app.acquire_token_by_device_flow(flow)

        if "access_token" in result:
            TOKEN_CACHE_FILE.write_text(self.cache.serialize())
            return result["access_token"]
        else:
            raise Exception(f"Token acquisition failed: {result}")