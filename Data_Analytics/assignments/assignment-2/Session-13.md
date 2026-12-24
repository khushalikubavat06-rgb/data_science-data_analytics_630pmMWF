

# Session-13

Que 1.
<p>Create 'society_recursion.ipynb' with society_units = [[120, 135, 98], [210, [75, 80], 60], [150, [[40, 45], 30]]], the monthly electricity units of flats in a fictional housing society's three wings, with some flats grouped in sub-lists. Write a recursive total_units(block) using isinstance(item, list). It must return 1043 for the whole society and 353, 425 and 265 for the wings. Hint: A number is the base case; a list calls total_units on each of its items.</p>

![alt text](image-38.png)

![alt text](image-39.png)

Que 2.
<p>Write a recursive nesting_depth(block, level=1) that returns the deepest nesting level of society_units (it must return 4, and 1 for [120, 135, 98]). Add a print at the start of every call that indents 4 spaces per level and shows the block, so the call stack is visible in the output. Run it on the whole society and keep the trace visible in the notebook.</p>

![alt text](image-40.png)

Que 3.
<p>Finish with a scope demo: set a global RATE_PER_UNIT = 7 and write bill_for_wing(block) that uses a local wing_bill and increments a global counter bills_generated with the global keyword. Call it for the three wings; bills must be 2471, 2975 and 1855 (total 7301) and the counter must end at 3. In the last cell, print wing_bill outside the function so the NameError stays visible. Submit the notebook.</p>

![alt text](image-41.png)

![alt text](image-42.png)