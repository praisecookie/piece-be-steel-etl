"""
Extracts late-night commit data from GitHub to measure the 'Stillness Proxy' in Lagos.
"""
import os
import json
from datetime import datetime

import requests
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")


def get_lagos_commits():
    """
    Scrapes the GitHub Events API for recent public activity.
    In a full-scale version, we would iterate through specific Lagos-based users.
    """
    url = "https://api.github.com/events"
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Error: {response.status_code} - {response.text}")
        return

    events = response.json()
    lagos_activity = []

    for event in events:
        # We look for PushEvents as a proxy for 'Deep Work' completion
        if event['type'] == 'PushEvent':
            # For this MVP, we capture timestamps.
            # (Context: In the final version, we filter by user location metadata)
            created_at = event['created_at']
            lagos_activity.append({
                "event_id": event['id'],
                "timestamp": created_at,
                "repo": event['repo']['name']
            })

    # Save raw data to your data folder
    os.makedirs('data', exist_ok=True)
    with open('data/github_activity.json', 'w') as f:
        json.dump(lagos_activity, f, indent=4)

    print(f"Captured {len(lagos_activity)} deep-work events. Signal secured.")


if __name__ == "__main__":
    get_lagos_commits()
