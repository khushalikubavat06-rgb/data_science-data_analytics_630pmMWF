

# Session-9

Que 1.
<p>Create 'tiffin_functions.ipynb' and define delivery_charge(distance_km, base=20, per_km=6): up to 2 km costs base, and beyond that it adds per_km for every extra km. Test delivery_charge(1.5) = 20, delivery_charge(5) = 38, delivery_charge(5, per_km=8) = 44 and delivery_charge(distance_km=10, base=30) = 78, printing each result. Hint: Keyword arguments let you skip the middle default.</p> 

![alt text](image-32.png)


Que 2.
<p>Define weekly_summary(days, orders) that returns three values: total orders, average rounded to 2 decimals, and the busiest day's name. Call it with days ['Mon' to 'Sun'] and orders [30, 40, 35, 50, 45, 60, 25], and unpack the result into three variables; it must give 285, 40.71 and 'Sat'. Call it again with a 3-day list of your own. Constraint: Do not use lambda, recursion or files yet.</p>

![alt text](image-33.png)

Que 3.
<p>Finish by defining tiffin_report(days, orders, price=80, discount_rate=0.0) that calls weekly_summary() and delivery_charge(5) and prints revenue after discount and total delivery fees (orders times the charge for 5 km). Defaults must print revenue 22800.0 and fees 10830; discount_rate=0.1 must print 20520.0. Export the notebook as 'tiffin_functions.py' and submit both files.</p>

![alt text](image-34.png)