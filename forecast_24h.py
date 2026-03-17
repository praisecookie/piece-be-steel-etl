"""
Loops through the next 24 hours using Google Maps predictive routing to capture the full Lagos Hustle cycle.
"""
import os
import json
import time
from datetime import datetime
import requests
from dotenv import load_dotenv

load_dotenv()
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")


def forecast_24h_traffic():
    print("Initiating 24-Hour Traffic Forecast. Waking up the time machine...")

    # We measure both directions of the Third Mainland Bridge to get the true heartbeat
    routes = {
        "Mainland_to_Island": {"origin": "6.5516,3.3995", "destination": "6.4548,3.4246"},
        "Island_to_Mainland": {"origin": "6.4548,3.4246", "destination": "6.5516,3.3995"}
    }

    forecast_data = []
    current_unix_time = int(time.time())

    # Loop from Hour 0 to Hour 23
    for hour_offset in range(24):
        # Move forward in time by 3600 seconds (1 hour) per loop
        future_time = current_unix_time + (hour_offset * 3600)
        human_readable_time = datetime.fromtimestamp(
            future_time).strftime('%Y-%m-%d %H:00')
        hour_of_day = datetime.fromtimestamp(future_time).hour

        print(f"Extracting predicted traffic for: {human_readable_time}")

        hourly_record = {
            "timestamp": human_readable_time,
            "hour_of_day": hour_of_day
        }

        for route_name, coords in routes.items():
            url = f"https://maps.googleapis.com/maps/api/directions/json?origin={coords['origin']}&destination={coords['destination']}&departure_time={future_time}&key={GOOGLE_MAPS_API_KEY}"

            response = requests.get(url).json()

            if response['status'] == 'OK':
                leg = response['routes'][0]['legs'][0]
                normal_time = leg['duration']['value']

                # Google returns 'duration_in_traffic' for future times based on historical algorithms
                traffic_time = leg.get(
                    'duration_in_traffic', leg['duration'])['value']

                delay = max(0, traffic_time - normal_time)
                congestion_pct = round((delay / normal_time) * 100, 2)

                hourly_record[f"{route_name}_congestion_pct"] = congestion_pct
            else:
                hourly_record[f"{route_name}_congestion_pct"] = 0

        forecast_data.append(hourly_record)

    os.makedirs('data', exist_ok=True)
    with open('data/traffic_24h_activity.json', 'w') as f:
        json.dump(forecast_data, f, indent=4)

    print("\n24-Hour forecast secured. The matrix is fully loaded.")


if __name__ == "__main__":
    forecast_24h_traffic()
