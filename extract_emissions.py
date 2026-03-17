"""
Extracts live PM2.5 and PM10 air quality data to proxy the noise of 
Lagos gridlock and diesel generators. Zero API keys required.
"""
import os
import json
from datetime import datetime
import requests


def get_lagos_noise():
    # Targeting the exact congestion hubs of the Lagos Hustle
    locations = {
        "Oshodi_Mainland": {"lat": 6.5568, "lon": 3.3488},
        "Lekki_Island": {"lat": 6.4584, "lon": 3.4917}
    }

    emissions_data = []

    for name, coords in locations.items():
        # Hitting Open-Meteo's open-source API (No key needed)
        url = f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={coords['lat']}&longitude={coords['lon']}&current=pm10,pm2_5&timezone=Africa%2FLagos"

        try:
            response = requests.get(url)
            response.raise_for_status()  # Will safely catch any connection errors

            data = response.json()
            current = data.get('current', {})

            record = {
                "timestamp": current.get('time', datetime.now().isoformat()),
                "location": name,
                "pm2_5_diesel_proxy": current.get('pm2_5', 0),
                "pm10_dust_proxy": current.get('pm10', 0)
            }
            emissions_data.append(record)

        except requests.exceptions.RequestException as e:
            print(f"Failed to fetch data for {name}: {e}")

    # Save to our data vault
    os.makedirs('data', exist_ok=True)
    with open('data/emissions_activity.json', 'w') as f:
        json.dump(emissions_data, f, indent=4)

    print(f"Captured environmental noise for Oshodi and Lekki. No gatekeepers. Signal secured.")


if __name__ == "__main__":
    get_lagos_noise()
