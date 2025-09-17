import matplotlib.pyplot as plt
from datetime import date, timedelta
from astral import LocationInfo
from astral.sun import sun

# --- Settings ---
LAT, LNG = 51.5074, -0.1278   # London
LOCATION = LocationInfo(latitude=LAT, longitude=LNG)
DAY_START = 7
DAY_END = 19

dates = []
solar_hour_lengths = []
solar_minute_lengths = []
solar_second_lengths = []

# Generate one day per week across the year
current_date = date(2025, 1, 1)
while current_date.year == 2025:
    s = sun(LOCATION.observer, date=current_date)
    sunrise = s['sunrise']
    sunset = s['sunset']

    # Day length in seconds
    day_secs = (sunset - sunrise).total_seconds()
    solar_hour = day_secs / 3600          # length of a solar hour in hours
    solar_minute = solar_hour / 60        # length of a solar minute in minutes
    solar_second = solar_minute / 60      # length of a solar second in seconds

    dates.append(current_date)
    solar_hour_lengths.append(solar_hour)
    solar_minute_lengths.append(solar_minute)
    solar_second_lengths.append(solar_second)

    current_date += timedelta(days=7)

# --- Plotting ---
plt.figure(figsize=(12, 6))
plt.plot(dates, solar_hour_lengths, label='Solar Hour (hours)')
plt.plot(dates, solar_minute_lengths, label='Solar Minute (minutes)')
plt.plot(dates, solar_second_lengths, label='Solar Second (seconds)')
plt.title('Solar Time Units Throughout the Year in London')
plt.xlabel('Date')
plt.ylabel('Length of Unit')
plt.legend()
plt.grid(True)
plt.show()