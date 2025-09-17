import requests
from datetime import datetime, timedelta
import time

# When the sun rises and sets
DAY_START = 7
DAY_END = 19
LAT, LNG = 51.5074, -0.1278   # London

def get_current_time():
    return datetime.now().astimezone()

def fetch_sun_times(lat, lng, date=None):
    url = "https://api.sunrise-sunset.org/json"
    params = {"lat": lat, "lng": lng, "formatted": 0}
    if date:
        params["date"] = date.isoformat()
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()["results"]
    sunrise = datetime.fromisoformat(data["sunrise"].replace("Z", "+00:00"))
    sunset  = datetime.fromisoformat(data["sunset"].replace("Z", "+00:00"))
    return sunrise, sunset

def get_oliver_time(now_local, sunrise_local, sunset_local, sunrise_next, sunset_prev):
    if sunrise_local <= now_local < sunset_local:
        total_day_secs = (sunset_local - sunrise_local).total_seconds()
        elapsed_secs = (now_local - sunrise_local).total_seconds()
        fraction = elapsed_secs / total_day_secs
        oliver_hour = DAY_START + fraction * (DAY_END - DAY_START)
        segment_length_secs = total_day_secs
    else:
        if now_local >= sunset_local:
            night_start = sunset_local
            next_sunrise = sunrise_next
        else:
            night_start = sunset_prev
            if night_start > now_local:
                night_start -= timedelta(days=1)
            next_sunrise = sunrise_local

        total_night_secs = (next_sunrise - night_start).total_seconds()
        elapsed_secs = (now_local - night_start).total_seconds()
        fraction = elapsed_secs / total_night_secs
        oliver_hour = 19 + fraction * 12
        if oliver_hour >= 24:
            oliver_hour -= 24
        segment_length_secs = total_night_secs

    hours = int(oliver_hour)
    minutes = int((oliver_hour - hours) * 60)
    seconds = int(((oliver_hour - hours) * 60 - minutes) * 60)

    solar_hour_secs = segment_length_secs / 12
    solar_second_secs = solar_hour_secs / 3600

    return f"{hours:02d}:{minutes:02d}:{seconds:02d}", solar_hour_secs, solar_second_secs

# --- Main program ---
if __name__ == "__main__":
    today = datetime.now().date()
    tomorrow = today + timedelta(days=1)
    yesterday = today - timedelta(days=1)

    sunrise_utc, sunset_utc = fetch_sun_times(LAT, LNG, today)
    sunrise_next, _ = fetch_sun_times(LAT, LNG, tomorrow)
    _, sunset_prev = fetch_sun_times(LAT, LNG, yesterday)

    sunrise_local = sunrise_utc.astimezone()
    sunset_local  = sunset_utc.astimezone()
    sunrise_next  = sunrise_next.astimezone()
    sunset_prev   = sunset_prev.astimezone()

    # Print summary once
    print("==== Solar Clock Summary ====")
    print(f"Today's real sunrise : {sunrise_local}")
    print(f"Today's real sunset  : {sunset_local}")

    day_length_secs = (sunset_local - sunrise_local).total_seconds()
    night_length_secs = (sunrise_next - sunset_local).total_seconds()


    solar_day_length = day_length_secs/43200
    solar_night_length = night_length_secs/43200
    print(f"Solar Day length: {round(solar_day_length, 2)}d ({round(solar_day_length*12, 2)}h)")
    print(f"Solar Night length: {round(solar_night_length, 2)}d ({round(solar_night_length*12, 2)}h)")
    
    # solar_hour_length_day = solar_day_length * 12
    # solar_hour_length_night = solar_night_length * 12
    # print(f"Solar Hour length (day): {round(solar_hour_length_day, 2)}h")
    # print(f"Solar Hour length (night): {round(solar_hour_length_night, 2)}h")
    

    



    # Continuous update of times
    try:
        while True:
            now_local = get_current_time()
            solar_time, _, _ = get_oliver_time(now_local, sunrise_local, sunset_local, sunrise_next, sunset_prev)
            print(f"Standard: {now_local.strftime('%H:%M:%S')} | Solar-clock: {solar_time}", end="\r", flush=True)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nClock stopped.")
