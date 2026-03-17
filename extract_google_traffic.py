"""
Extracts live bidirectional traffic data across multiple Lagos arteries.
"""
import os
import json
from datetime import datetime
import requests
from dotenv import load_dotenv

load_dotenv()
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")


def get_google_traffic():
    # Defining the core arteries of the Lagos Hustle
    routes = {
        "Bridge_Mainland_to_Island": {"origin": "6.5516,3.3995", "destination": "6.4548,3.4246"},
        "Bridge_Island_to_Mainland": {"origin": "6.4548,3.4246", "destination": "6.5516,3.3995"},
        # Ikeja to Oshodi
        "Mainland_Oshodi_Artery": {"origin": "6.6018,3.3515", "destination": "6.5568,3.3488"},
        # Lekki Phase 1 to VI
        "Island_Lekki_Artery": {"origin": "6.4354,3.4810", "destination": "6.4584,3.4917"}
    }

    traffic_records = []

    for route_name, coords in routes.items():
        url = f"https://maps.googleapis.com/maps/api/directions/json?origin={coords['origin']}&destination={coords['destination']}&departure_time=now&key={GOOGLE_MAPS_API_KEY}"

        response = requests.get(url)
        if response.status_code != 200:
            continue

        data = response.json()
        if data['status'] != 'OK':
            print(f"Skipping {route_name} - API Error: {data['status']}")
            continue

        leg = data['routes'][0]['legs'][0]
        normal_time_secs = leg['duration']['value']
        traffic_time_secs = leg['duration_in_traffic']['value']

        traffic_delay_secs = max(0, traffic_time_secs - normal_time_secs)
        congestion_pct = round(
            (traffic_delay_secs / normal_time_secs) * 100, 2)

        traffic_records.append({
            "timestamp": datetime.now().isoformat(),
            "route": route_name,
            "normal_time_mins": round(normal_time_secs / 60, 2),
            "actual_time_mins": round(traffic_time_secs / 60, 2),
            "delay_mins": round(traffic_delay_secs / 60, 2),
            "congestion_percentage": congestion_pct
        })

    os.makedirs('data', exist_ok=True)
    with open('data/traffic_activity.json', 'w') as f:
        json.dump(traffic_records, f, indent=4)

    print(f"Captured multi-artery Google Maps data. Signal secured.")


if __name__ == "__main__":
    get_google_traffic()
