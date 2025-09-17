import requests
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
import time

#When the sun rises and sets
DAY_START = 7
DAY_END = 19
LAT, LNG = None, None
# LOCAL_TZ = ZoneInfo("Europe/London")

def get_current_time():
    return datetime.now().astimezone()

def fetch_sun_times(lat, lng, date=None):
    """Fetch sunrise and sunset (UTC) for a given date (optional)."""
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


def get_oliver_time(now_local, sunrise_local, sunset_local):
    if sunrise_local <= now_local < sunset_local:
        #If during the day time (sun is up)
        total_day_secs = (sunset_local - sunrise_local).total_seconds()
        elapsed_secs = (now_local - sunrise_local).total_seconds()
        fraction_seconds_passed = elapsed_secs / total_day_secs

        solar_hour = DAY_START + fraction_seconds_passed * (DAY_END - DAY_START)

    else:
        # During the night
        if now_local >= sunset_local:
            night_start  = sunset_local
            next_sunrise = sunrise_next
        else:  # after midnight, before sunrise
            # Shift sunset_prev to yesterday in local time
            night_start  = sunset_prev
            if night_start > now_local:
                night_start -= timedelta(days=1)
            next_sunrise = sunrise_local

        total_real = (next_sunrise - night_start).total_seconds()
        elapsed    = (now_local - night_start).total_seconds()
        fraction   = elapsed / total_real
        oliver_hour = 19.0 + fraction * 12.0
        if oliver_hour >= 24:
            oliver_hour -= 24
    # ---- Break into h, m, s ----
    hours   = int(solar_hour)
    minutes = int((solar_hour - hours) * 60)
    seconds = int(((solar_hour - hours) * 60 - minutes) * 60)

    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


# Example usage:
if __name__ == "__main__":
    # Coordinates for London, UK
    LAT, LNG = 51.5074, -0.1278
    
    times = fetch_sun_times(LAT, LNG)
    sunrise_utc, sunset_utc = fetch_sun_times(LAT, LNG)
    sunrise_local = sunrise_utc.astimezone()
    sunset_local  = sunset_utc.astimezone()

    print(f"Today's real sunrise : {sunrise_local}")
    print(f"Today's real sunset  : {sunset_local}")
    print("Press Ctrl+C to stop.\n")

    while True:
        now_local = get_current_time()
        solar_time = get_oliver_time(now_local, sunrise_local, sunset_local)
        print(f"Standard: {now_local.strftime('%H:%M:%S')} | Solar-clock: {solar_time}",
              end="\r", flush=True)
        time.sleep(1)