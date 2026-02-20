#!/usr/bin/env python3
"""Upload a local JPEG/PNG as the signed-in user's profile photo via Microsoft Graph.

Usage:
  python upload_profile_photo.py path/to/photo.jpg

This script uses the existing `GraphAuth` class and requests the
`User.ReadWrite` scope to update the profile photo.
"""
import mimetypes
import sys
from pathlib import Path
import requests
from outreach.graph_auth import GraphAuth


def upload_photo(photo_path: Path) -> bool:
    scopes = ["User.ReadWrite", "User.Read"]
    auth = GraphAuth(scopes=scopes)
    token = auth.get_token()

    url = "https://graph.microsoft.com/v1.0/me/photo/$value"
    headers = {
        "Authorization": f"Bearer {token}",
    }

    # Determine content-type from file extension
    ctype, _ = mimetypes.guess_type(str(photo_path))
    if not ctype:
        # Default to jpeg
        ctype = "image/jpeg"

    with photo_path.open("rb") as f:
        data = f.read()

        headers["Content-Type"] = ctype
        resp = requests.put(url, headers=headers, data=data)
    if resp.status_code in (200, 201, 204):
        print(f"Uploaded profile photo from {photo_path}")
        return True
    else:
        print(f"Failed to upload photo: {resp.status_code} - {resp.text}")
        return False


def main():
    if len(sys.argv) < 2:
        print("Usage: python upload_profile_photo.py path/to/photo.jpg")
        sys.exit(2)

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"File not found: {path}")
        sys.exit(1)

    upload_photo(path)


if __name__ == "__main__":
    main()
