
# Session-23

Que 1.
<p>Create 'weather_project.ipynb' that calls the Open-Meteo forecast API ('https://api.open-meteo.com/v1/forecast') for Ahmedabad (23.03, 72.58), Surat (21.17, 72.83), Rajkot (22.30, 70.80), Bhuj (23.25, 69.67) and Vadodara (22.31, 73.18) with params daily='temperature_2m_max,temperature_2m_min,precipitation_sum', forecast_days=7 and timezone='Asia/Kolkata'. Save 35 rows to 'gujarat_forecast.csv' with city, date, temp_max_c, temp_min_c and rain_mm. Constraint: Use the csv module.</p>

![alt text](image-77.png)

![alt text](image-78.png)

![alt text](image-79.png)

Que 2.
<p>In 'weather_project.ipynb', build a multi-API chain for 'Gandhinagar', 'Anand' and 'Mehsana': call the Open-Meteo geocoding API ('https://geocoding-api.open-meteo.com/v1/search' with name and count=1) for latitude and longitude, then the forecast API with those values. Pick each city's best outdoor fest day (lowest rain_mm among days with temp_max_c at or below 36, or null if none) and save the picks to 'outdoor_days.json'. Hint: The geocoding matches are inside the 'results' list.</p>


![alt text](image-80.png)

![alt text](image-81.png)

![alt text](image-82.png)

Que 3.
<p>Finish with 'weather_brief.py' that reads 'gujarat_forecast.csv' and prints the hottest city-day and the city with the most total rain. Add fetch_forecast(lat, lon) that uses timeout=10 and try/except requests.exceptions.RequestException so a failed call prints a message and returns None. Test it once with a valid call for Bhuj and once with an unreachable host, run the script with `python weather_brief.py`, and submit it.</p>

![alt text](image-83.png)