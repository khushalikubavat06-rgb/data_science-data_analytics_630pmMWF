
# Session-25

Que 1.
<p>Create 'aqi_insights.ipynb' that loads 'aqi_hourly_raw.json' and 'aqi_tracker.csv' from the last session. Find the most volatile city using statistics.pstdev() of its non-None hourly values, list the cities whose avg_pm25 is below the mean of all cities' averages, and count the hourly readings above 60 across all cities. Save the answers to 'aqi_insights.json'. Hint: If you missed the last session, fetch 24 PM2.5 values for any 5 cities and save them in the same shapes.</p>

![alt text](image-91.png)

![alt text](image-92.png)

![alt text](image-93.png)

Que 2.
<p>Rank the cities 1 to 10 by avg_pm25 from highest to lowest and label each with your own simple band: up to 30 'Good', up to 60 'Satisfactory', up to 90 'Moderate', up to 120 'Poor', above 120 'Very poor'. Save 'aqi_ranking.csv' with rank, city, avg_pm25 and band, and print the top 3 cities.</p>

![alt text](image-94.png)

Que 3.
<p>Write 'aqi_hourly_job.py' with run_once() that fetches the 10 cities and appends one row per city (timestamp, city, pm2_5 for the current hour) to 'aqi_history.csv', writing the header only once. Add a loop using INTERVAL_SECONDS = 3600, but test with INTERVAL_SECONDS = 20 and ROUNDS = 3. After the test run the file must hold 30 data rows. Hint: Use datetime.now().hour as the index into the 24 hourly values.</p>

```

import requests
import csv
import os
import time
from datetime import datetime

# Test settings
INTERVAL_SECONDS = 20
ROUNDS = 3

# API URL
API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

# Ten cities and their coordinates
cities = {
    "Ahmedabad": (23.03, 72.58),
    "Surat": (21.17, 72.83),
    "Vadodara": (22.31, 73.18),
    "Rajkot": (22.30, 70.80),
    "Mumbai": (19.08, 72.88),
    "Delhi": (28.61, 77.21),
    "Pune": (18.52, 73.86),
    "Bengaluru": (12.97, 77.59),
    "Chennai": (13.08, 80.27),
    "Kolkata": (22.57, 88.36)
}

CSV_FILE = "aqi_history.csv"


def run_once():

    current_time = datetime.now()
    current_hour = current_time.hour
    timestamp = current_time.strftime("%Y-%m-%d %H:%M:%S")

    # Check whether the CSV file already has a header
    write_header = not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0

    with open(CSV_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        # Write header only once
        if write_header:
            writer.writerow(["timestamp", "city", "pm2_5"])

        # Fetch readings for all cities
        for city, coordinates in cities.items():

            latitude, longitude = coordinates

            params = {
                "latitude": latitude,
                "longitude": longitude,
                "hourly": "pm2_5",
                "forecast_days": 1,
                "timezone": "Asia/Kolkata"
            }

            try:
                response = requests.get(
                    API_URL,
                    params=params,
                    timeout=30
                )

                response.raise_for_status()

                data = response.json()

                hourly_values = data["hourly"]["pm2_5"]

                # Select current hour's reading
                pm25 = hourly_values[current_hour]

            except (requests.RequestException, KeyError, IndexError) as error:
                print(f"Error fetching {city}: {error}")
                pm25 = None

            writer.writerow([timestamp, city, pm25])

            print(city, ":", pm25)

    print("One round completed!")


# Run the job three times
if __name__ == "__main__":

    for round_number in range(ROUNDS):

        print(f"\nStarting round {round_number + 1} of {ROUNDS}")

        run_once()

        if round_number < ROUNDS - 1:
            print(f"Waiting {INTERVAL_SECONDS} seconds...")
            time.sleep(INTERVAL_SECONDS)

    print("\nJob completed successfully!")

```


Que 4.
<p>Finish by adding fetch_city(lat, lon, retries=3) to 'aqi_hourly_job.py' using timeout=10, waiting 2 ** attempt seconds before a retry on HTTP 429 or a RequestException, and writing each failure with a timestamp to 'aqi_errors.log'. Test once with hourly='not_a_variable' (the API replies 400) and once with an unreachable host; the log must have at least 2 lines. Submit the script and log.</p>

```
import requests
import csv
import os
import time
from datetime import datetime


def log_error(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("aqi_errors.log", "a") as file:
        file.write(f"{timestamp} - {message}\n")


def fetch_city(lat, lon, retries=3, hourly="pm2_5", host=None):

    api_url = host or "https://air-quality-api.open-meteo.com/v1/air-quality"

    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": hourly,
        "forecast_days": 1,
        "timezone": "Asia/Kolkata"
    }

    for attempt in range(retries):

        try:
            response = requests.get(
                api_url,
                params=params,
                timeout=10
            )

            # Retry HTTP 429
            if response.status_code == 429:
                raise requests.exceptions.HTTPError(
                    "HTTP 429: Too many requests"
                )

            response.raise_for_status()

            data = response.json()
            return data["hourly"]["pm2_5"]

        except requests.exceptions.RequestException as error:

            log_error(f"Request failed: {error}")

            if attempt < retries - 1:
                wait_time = 2 ** attempt
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)

        except (KeyError, TypeError) as error:

            log_error(f"Invalid API response: {error}")
            return None

    return None

```
**Update**

```
            hourly_values = fetch_city(latitude, longitude)

            if hourly_values is not None:
                pm25 = hourly_values[current_hour]
            else:
                pm25 = None

            writer.writerow([timestamp, city, pm25])
            print(city, ":", pm25)
```
```
if __name__ == "__main__":

    print("Testing HTTP 400 error...")

    fetch_city(
        23.03,
        72.58,
        hourly="not_a_variable"
    )
```
```
if __name__ == "__main__":

    print("Testing HTTP 400 error...")

    fetch_city(
        23.03,
        72.58,
        hourly="not_a_variable"
    )

    print("Testing unreachable host...")

    fetch_city(
        23.03,
        72.58,
        host="https://this-host-does-not-exist.invalid"
    )
```