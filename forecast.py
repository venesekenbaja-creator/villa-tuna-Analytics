import urllib.request
import json
from datetime import date, timedelta
LAT = 8.3689
LON = 124.8649
def get_weather():
    url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&daily=temperature_2m_max,precipitation_sum&timezone=Asia%2FManila&forecast_days=2"
    with urllib.request.urlopen(url, timeout=10) as r:
        return json.loads(r.read())['daily']
def forecast():
    daily = get_weather()
    tomorrow = date.today() + timedelta(days=1)
    temp = daily['temperature_2m_max'][1]
    rain = daily['precipitation_sum'][1]
    print(f"\n=== VILLA TUNA ANALYTICS ===")
    print(f"Tomorrow: {tomorrow} | Temp: {temp}C | Rain: {rain}mm")
    if rain > 10:
        print("LOW DEMAND - Prepare 30% LESS")
    elif temp >= 34:
        print("HIGH SPOILAGE - Prepare 20% LESS, MORE ice")
    elif temp >= 30 and rain < 2:
        print("HIGH DEMAND - Prepare 20% MORE")
    else:
        print("NORMAL DEMAND - Prepare NORMAL")
if __name__ == "__main__":
    forecast()
