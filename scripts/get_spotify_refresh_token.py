#!/usr/bin/env python3
"""Get a new Spotify refresh token for the SPOTIFY_REFRESH_TOKEN GitHub secret.

Spotify refresh tokens expire 6 months after authorization, so this needs to be
re-run roughly twice a year. Uses only the standard library.

Usage:
    python scripts/get_spotify_refresh_token.py [--redirect-uri URI]

The redirect URI must be listed under your app's settings in the Spotify
developer dashboard. Spotify requires a loopback IP (127.0.0.1), not "localhost".
"""

import argparse
import base64
import getpass
import json
import os
import secrets
import sys
import urllib.error
import urllib.parse
import urllib.request

AUTHORIZE_URL = "https://accounts.spotify.com/authorize"
TOKEN_URL = "https://accounts.spotify.com/api/token"
SCOPES = "user-read-currently-playing user-read-recently-played user-top-read"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--redirect-uri", default="http://127.0.0.1:8888/callback")
    args = parser.parse_args()

    client_id = os.environ.get("SPOTIFY_CLIENT_ID") or input("Spotify client ID: ").strip()
    client_secret = os.environ.get("SPOTIFY_CLIENT_SECRET") or getpass.getpass("Spotify client secret: ").strip()

    state = secrets.token_urlsafe(16)
    auth_url = AUTHORIZE_URL + "?" + urllib.parse.urlencode({
        "client_id": client_id,
        "response_type": "code",
        "redirect_uri": args.redirect_uri,
        "scope": SCOPES,
        "state": state,
    })

    print("\n1. Open this URL in your browser and approve access:\n")
    print(f"   {auth_url}\n")
    print("2. You'll be redirected to a page that probably won't load. That's fine.")
    print("   Copy the full URL from the address bar and paste it here.\n")
    redirected = input("Redirected URL: ").strip()

    params = urllib.parse.parse_qs(urllib.parse.urlparse(redirected).query)
    if "error" in params:
        sys.exit(f"Authorization failed: {params['error'][0]}")
    if params.get("state", [None])[0] != state:
        sys.exit("State mismatch: paste the URL from this run's authorization, not an older one.")
    code = params.get("code", [None])[0]
    if not code:
        sys.exit("No ?code= found in that URL.")

    auth_header = base64.b64encode(f"{client_id}:{client_secret}".encode()).decode()
    request = urllib.request.Request(
        TOKEN_URL,
        data=urllib.parse.urlencode({
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": args.redirect_uri,
        }).encode(),
        headers={"Authorization": f"Basic {auth_header}"},
    )
    try:
        with urllib.request.urlopen(request) as response:
            tokens = json.load(response)
    except urllib.error.HTTPError as e:
        sys.exit(f"Token exchange failed ({e.code}): {e.read().decode()}")

    print("\nNew refresh token (set it as the SPOTIFY_REFRESH_TOKEN repo secret):\n")
    print(tokens["refresh_token"])
    print("\nThis token expires in about 6 months.")


if __name__ == "__main__":
    main()
