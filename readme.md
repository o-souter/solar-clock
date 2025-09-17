# Solar Clock

A Python-based clock that stretches or shrinks time so that **sunrise always occurs at 7 AM** and **sunset at 7 PM**, adapting hours, minutes, and seconds to the natural day/night length at any location.

## How It Works

1. **Fetch Sunrise and Sunset:** The program uses the [sunrise-sunset.org API](https://sunrise-sunset.org/api) to get the sunrise and sunset times for a given latitude and longitude.  
2. **Calculate Solar Time:**  
   - Daytime (sunrise → sunset) is scaled to 12 “solar hours.”  
   - Nighttime (sunset → next sunrise) is also scaled to 12 “solar hours.”  
   - Minutes and seconds are stretched/shrunk proportionally.  
3. **Display:** Shows the standard local time alongside the solar time, updating every second.  
4. **Summary Log:** Prints a one-time comparison of day/night lengths and solar hour/minute/second lengths in natural units (hours, minutes, seconds).
