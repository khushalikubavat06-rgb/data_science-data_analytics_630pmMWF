

# Session-19

Que 1.
<p>Create 'gym_members.ipynb' and define a class Member with __init__(self, name, age, plan) storing name, age and plan ('Monthly', 'Quarterly' or 'Annual') and an empty list visits. Create five Member objects for a fictional gym you name, and print each object's name, age and plan using attribute access.</p>

![alt text](image-61.png)

Que 2.
<p>Add methods check_in(date_text) that appends to visits, visit_count() that returns len(visits), and plan_price() that returns 1200 for Monthly, 3300 for Quarterly and 11000 for Annual. Check in the first object on '2026-03-01', '2026-03-03' and '2026-03-05' and the second on two dates, then print visit_count() and plan_price() for all five objects. Hint: Create visits inside __init__, not at class level, so each object gets its own list.</p>

![alt text](image-62.png)

Que 3.
<p>Finish with six Member objects whose plans are Monthly, Monthly, Quarterly, Annual, Quarterly, Monthly. Add check-ins so the visit counts differ, then print total revenue (it must be 21200) and the name of the member with the most visits, and write the same lines to 'gym_report.txt'. Run Restart & Run All and submit. Constraint: Do not use inheritance yet.

![alt text](image-63.png)