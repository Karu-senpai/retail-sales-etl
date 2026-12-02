import requests  
import csv  
from datetime import datetime
from pathlib import Path

API_KEY = 'your_api_key_here'
CITY = 'London'
LAT, LON = 51.5074, -0.1278
URL = f'https://api.openweathermap.org/data/2.5/weather?lat={LAT}&lon={LON}&appid={API_KEY}&units=metric'
# Save the CSV next to this script, no matter which folder it is run from
CSV_PATH = Path(__file__).resolve().parent / 'weather_data.csv'

try:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    weather = {
        'city': CITY,
        'temperature': data['main']['temp'],
        'description': data['weather'][0]['description'],
        'timestamp': datetime.now().isoformat()
    }

    with open(CSV_PATH, 'a', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=weather.keys())
        if csvfile.tell() == 0:
            writer.writeheader()
        writer.writerow(weather)

    print("Data ingested and saved!")

except Exception as e:
    print(f"Error fetching data: {e}")