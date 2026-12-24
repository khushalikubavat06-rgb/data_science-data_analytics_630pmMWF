
# Session-21

Que 1.
<p>Create 'gym_inheritance.ipynb' with a base class Member (name, age) whose monthly_fee() returns 1200 and describe() returns a text line. Add subclasses StudentMember and PremiumMember using single inheritance and super().__init__(); PremiumMember also takes trainer_name. Create one object of each and print describe() for all three to show the inherited method works without rewriting it.</p>

![alt text](image-67.png)

Que 2.
<p>Override monthly_fee() so StudentMember pays 20% less (960) and PremiumMember pays 800 more (2000). Put one Member, one StudentMember and one PremiumMember in a list and call monthly_fee() on each in a loop, printing type(m).__name__ with each fee. Hint: Call super().monthly_fee() inside PremiumMember so the base fee is reused.</p>

![alt text](image-68.png)

Que 3.
<p>Finish with total_monthly_income(members) that sums monthly_fee() over any list of members. Build 8 members (3 Member, 3 StudentMember, 2 PremiumMember); it must return 10480. Use isinstance() to count the students (3) and print a final table of class name, count and income per class. Run Restart & Run All and submit.</p>

![alt text](image-69.png)

