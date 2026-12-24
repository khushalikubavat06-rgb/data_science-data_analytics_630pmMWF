

# Session-17

Que 1.
<p>Create a custom module 'autofare_utils.py' for a fictional auto-rickshaw service with calculate_fare(distance_km, waiting_minutes=0): Rs 25 for the first 1.5 km, Rs 13 for every extra km and Rs 1 per waiting minute, rounded up with math.ceil(). Import it in 'autofare_trips.ipynb' and check calculate_fare(1) = 25, calculate_fare(5, 4) = 75 and calculate_fare(10) = 136.</p>

```
 #import math

# Calculate auto-rickshaw fare

#def calculate_fare(distance_km, waiting_minutes=0):

#   if distance_km <= 1.5:
#        fare = 25
#    else:
#        extra_distance = distance_km - 1.5
#        fare = 25 + (extra_distance * 13)

#    fare = fare + waiting_minutes

#    return math.ceil(fare) 

```
![alt text](image-55.png)

Que 2.
<p>In 'autofare_trips.ipynb', add night_fare(distance_km, start_hour) to 'autofare_utils.py' with a 25% surcharge before 5:00 or from 22:00, rounded up. Parse five trips such as ('2026-03-14 23:10', 6.2) with datetime.strptime, print each fare, then print statistics.mean() and statistics.median() of the fares and save trips and fares to 'autofare_trips.json' with json. ('2026-03-15 13:00', 1.2) must give 25. Hint: Use the format '%Y-%m-%d %H:%M' and the .hour attribute.</p>

```
#import math
#def calculate_fare(distance_km, waiting_minutes=0):

#    if distance_km <= 1.5:
#        fare = 25
#    else:
#        fare = 25 + (distance_km - 1.5) * 13

#    fare = fare + waiting_minutes

 #   return math.ceil(fare)

#def night_fare(distance_km, start_hour):

#    fare = calculate_fare(distance_km)

#    if start_hour < 5 or start_hour >= 22:
#        fare = math.ceil(fare * 1.25)

#    return fare

```
![alt text](image-56.png)


Que 3.
<p>Create a virtual environment with `python -m venv autofare_env`, activate it, run `pip install requests`, then save `pip freeze > requirements.txt` and `pip list > pip_list.txt`. From the folder holding your module run `python -c "import autofare_utils; print(autofare_utils.calculate_fare(5, 4))" > venv_check.txt`, which must contain 75. Hint: Activate with autofare_env\Scripts\activate on Windows or source autofare_env/bin/activate on Mac and Linux. Constraint: Install only requests.</p>

```
import math

def calculate_fare(distance_km, waiting_minutes=0):

    if distance_km <= 1.5:
        fare = 25
    else:
        fare = 25 + (distance_km - 1.5) * 13

    fare = fare + waiting_minutes

    return math.ceil(fare)


def night_fare(distance_km, start_hour):

    fare = calculate_fare(distance_km)

    if start_hour < 5 or start_hour >= 22:
        fare = math.ceil(fare * 1.25)

    return fare

```