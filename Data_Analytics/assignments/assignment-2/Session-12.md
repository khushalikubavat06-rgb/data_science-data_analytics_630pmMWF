

# Session-12

Que 1.
<p>Create 'upi_functional.ipynb' with a list txns of 10 fictional UPI transactions as dicts with id ('T001' to 'T010'), merchant, amount and status. Use amounts 120, 2500, 45, 18000, 760, 330, 5200, 90, 1499, 60, make T004 and T008 'FAILED' and the rest 'SUCCESS', and give merchants messy names like ' sharma chai ' and 'CITY MEDICAL'. Use sorted() with a lambda key to print the top 3 by amount: T004, T007, T002. Constraint: Do not use loops or comprehensions.</p>

![alt text](image-35.png)

Que 2.
<p>In 'upi_functional.ipynb', use map() with a lambda to produce clean merchant names (strip() and title()), a second map() to add a 0.5% fee rounded to 2 decimals to every amount, and filter() with a lambda to keep only SUCCESS transactions of 500 or more. Wrap each result in list() and print it. The filtered list must hold 4 transactions: T002, T005, T007 and T009.</p>

![alt text](image-36.png)

Que 3.
<p>Finish by importing reduce from functools and using it to compute the total of SUCCESS amounts (10514) and the largest single SUCCESS amount (5200). Print both, plus the same total computed with sum() over a map(), to prove they match. Run Restart & Run All and submit the notebook. Constraint: Do not use loops or comprehensions anywhere in this notebook.</p>

![alt text](image-37.png)
