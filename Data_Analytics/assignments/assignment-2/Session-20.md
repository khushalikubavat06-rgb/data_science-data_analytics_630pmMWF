
# Session-20

Que 1.
<p>Create 'gym_encapsulation.ipynb' and copy your Member class (name, age, plan, visits) from 'gym_members.ipynb'. Make age private as __age with get_age() and set_age(new_age), and make the setter raise ValueError unless age is 14 to 80. Test set_age with 25, 12 and 81 using try/except, printing what happens. Hint: If you missed the last session, a Member with __init__(name, age, plan) is enough.</p>

![alt text](image-64.png)

Que 2.
<p>Add a private __fee_due to Member, set from the plan price (Monthly 1200, Quarterly 3300, Annual 11000), with pay(amount) and balance_due(). pay() must raise ValueError for amounts of 0 or less or above the balance. A Quarterly member paying 1000 then 2300 must reach 0. Then print member.__fee_due outside the class to show the AttributeError, and print member._Member__fee_due to show name mangling.</p>

![alt text](image-65.png)

Que 3.
<p>Finish with a class GymDesk whose only public method is renew_membership(member, months). It must hide its steps in two private methods: one that returns the amount (1200 per month for a Monthly member, 10% off for 6 or more months) and one that returns the valid-till date using datetime and timedelta of 30 days per month from 2026-04-01. Print the receipt dictionaries for 1, 3 and 6 months; 6 months must be 6480.</p>

![alt text](image-66.png)

