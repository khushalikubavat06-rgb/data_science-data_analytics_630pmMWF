## Assessments

## Senario - 1
SCENARIO:
You are a data analyst at a food delivery startup. The company has two years of order data sitting in spreadsheets but all decisions are still made by gut feeling. Leadership asks you to map out exactly what steps the team would follow to build a tool that predicts which restaurant zones will face peak demand between 7–9 PM — and they
want to know where modern AI tools fit into that process.

# Question: 
 Walk through every stage of the Data Science Lifecycle as it applies to this problem.For each stage — Problem Definition, Data Collection Data Preparation, Exploration, Modelling,and Evaluation — state what concrete deliverable that stage produces. Then identify two specific
stages where Generative AI tools could meaningfully accelerate the work, explain the task they would assist with, and describe one risk of relying on AI output without human review at each of those stages.

```
**Data Science Lifecycle: Predicting Peak Demand in Food Delivery**

The goal of this project is to build a predictive tool that identifies which restaurant zones will experience high demand between 7 PM and 9 PM. The company can use this prediction to prepare restaurants, delivery partners, and resources in advance.
- The Data Science Lifecycle has six main stages.

# 1. Problem Definition
What happens: First, the team understands the business problem and decides what needs to be predicted.
- Study the company's problem of unexpected peak demand.
- Define the target: predict restaurant zones with high order demand between 7 PM and 9 PM.
- Decide the prediction unit, such as orders per zone per evening.
- Identify the users of the tool, such as operations managers.

# 2. Data Collection
What happens: The team collects the required data from the company's two years of order spreadsheets.

*Data may include:*
- Order date and time.
- Restaurant name and location.
- Restaurant zone.
- Number of orders.
- Order status.
- Delivery time.
- Customer location.
The team may also collect external information such as weather, holidays, and special events.

# 3. Data Preparation
What happens: The collected data is cleaned and organized before analysis.
- Remove duplicate orders.
- Handle missing values.
- Correct incorrect dates and times.
- Standardize restaurant zone names.
- Convert date and time into useful formats.
- Create a target label for high-demand zones.

# 4. Exploration (Exploratory Data Analysis)
What happens: The team studies the data to understand demand patterns.
- Find which zones receive the most orders.
- Compare weekday and weekend demand.
- Analyze order patterns between 7 PM and 9 PM.
- Identify seasonal and holiday trends.
- Create graphs and charts to understand demand.
For example, the team may discover that Zone A receives more orders on weekends than weekdays.

5. Modelling
What happens: The team builds a machine learning model using historical data.
- Split the dataset into training and testing data based on time.
- Select suitable algorithms such as Random Forest or XGBoost.
- Train the model using historical order patterns.
- Predict the demand level for each restaurant zone between 7 PM and 9 PM.

6. Evaluation
What happens: The team checks whether the model makes accurate and useful predictions.
- Compare predicted demand with actual demand.
- Measure performance using suitable metrics such as precision, recall, F1-score, and MAE.
- Check whether the model correctly identifies high-demand zones.
- Improve the model if its predictions are not reliable.
- Confirm that the predictions are useful for business decisions.

**Where Generative AI tools can help**
Generative AI tools such as ChatGPT can accelerate two important stages.
# 1. Data Preparation
How AI helps:
- Generate Python code using Pandas to clean spreadsheet data.
- Suggest ways to handle missing values and duplicate records.
- Help standardize date, time, and restaurant zone formats.
Risk: AI may generate incorrect cleaning code or remove useful data. Human analysts must review and test the code before using it.
# 2. Exploration (EDA)
How AI helps:
- Generate Python code for charts and graphs.
- Summarize demand patterns from analysis results.
- Suggest useful questions, such as comparing weekend and weekday demand.
Risk: AI may identify false patterns or make incorrect conclusions. Analysts must verify its findings using actual data.

```

## Senario - 2
SCENARIO: You are collaborating with two other developers on a food delivery project. One teammate is writing the data-cleaning script, another is building the reporting script, and you are building the order-tracking script. Every time any of you pushes code to the main branch, the others' work breaks. Your manager insists the main branch must always be in a working state.

# Question: 
Explain how a Git branching strategy resolves this coordination problem without slowing the team down. Describe the exact sequence of Git commands each team member would use — from creating their own branch through to raising a Pull Request and completing a reviewed merge. Then describe one realistic merge conflict that could occur in this scenario and how you would resolve it.

```
**Git Branching Strategy for Team Collaboration**
In this food delivery project, three developers are working on different scripts:

1. Developer 1 – Data-cleaning script.
2. Developer 2 – Reporting script.
3. Developer 3 – Order-tracking script (my work).
If everyone directly pushes their code to the main branch, it can break other developers' work.

The solution is to use a Git Branching Strategy.

# 1. How Git Branching Solves the Problem
Git branching allows each developer to work independently without affecting the main branch.
- Each developer creates their own branch.
- They write and test code separately.
- They push their branch to GitHub.
- They create a Pull Request (PR).
- Other team members review the code.
- After approval and successful tests, the code is merged into main.
The main branch remains stable because unfinished code is not directly added to it.

# 2. Exact Sequence of Git Commands
Step 1: Get the latest main branch
Every developer first downloads the latest project changes.
git checkout main
git pull origin main


Step 2: Create a separate branch
Each developer creates their own branch.

Developer 1 – Data cleaning:
git checkout -b feature/data-cleaning


Developer 2 – Reporting:
git checkout -b feature/reporting


Developer 3 – Order tracking:
git checkout -b feature/order-tracking


Step 3: Write and save the code
Each developer works on their own script.

For example, I work on order_tracking.py.

After completing the changes, I use:
git add order_tracking.py

git commit -m "Add order tracking functionality"

Other developers use similar commands for their scripts.
Step 4: Push the branch to GitHub
Each developer uploads their branch.
git push -u origin feature/order-tracking

Other developers replace the branch name with their own branch names.
Step 5: Create a Pull Request
On GitHub:
1. Open the project repository.
2. Select Pull Requests.
3. Click New Pull Request.
4. Select the feature branch as the source.
5. Select main as the destination.
6. Add a description of the changes.
7. Click Create Pull Request.
Step 6: Review the code

*Another team member or reviewer checks:*
- Whether the code works correctly.
- Whether it follows project standards.
- Whether it affects other scripts.
- Whether automated tests pass.
If changes are required, the developer updates the code and pushes again:
git add .
git commit -m "Fix review comments"
git push origin feature/order-tracking


*The existing Pull Request updates automatically.*
Step 7: Merge the Pull Request
After approval and successful checks, the reviewer clicks Merge Pull Request on GitHub.

*Then the developer updates their local main branch:*
git checkout main
git pull origin main

*The feature branch can be deleted after merging:*
git branch -d feature/order-tracking


3. Example of a Merge Conflict
A merge conflict can happen when two developers modify the same line in the same file.

Example:

Suppose both the reporting developer and order-tracking developer modify config.py.

Developer 1 writes:
DELIVERY_FEE = 30


Developer 3 writes:
DELIVERY_FEE = 40


Git cannot automatically decide which value should be used.
How to resolve the conflict
Step 1: Update the main branch.
git checkout main
git pull origin main


Step 2: Return to your feature branch.
git checkout feature/order-tracking


Step 3: Merge the latest main branch into your feature branch.
git merge main


Git will show a merge conflict in config.py.

Step 4: Open config.py and resolve the conflict.

Git may show:
<<<<<< HEAD
DELIVERY_FEE = 40
=======
DELIVERY_FEE = 30
>>>>>>> main


After discussing with the team, suppose they decide that the correct delivery fee is ₹30.

Replace the conflict section with:
DELIVERY_FEE = 30


Remove all conflict markers.

Step 5: Save and test the file.

Step 6: Complete the merge resolution.
git add config.py
git commit -m "Resolve delivery fee merge conflict"
git push origin feature/order-tracking


The updated changes will appear in the existing Pull Request for another review.
4. Advantages of Git Branching
1. Independent work: Developers can work on different features simultaneously.
2. Main branch stability: Incomplete code does not directly affect main.
3. Code review: Pull Requests help identify mistakes before merging.
4. Easy collaboration: Developers can combine their work safely.
5. Conflict management: Git helps identify and resolve conflicting changes.

```

## Senario - 3
SCENARIO: You are a data analyst automating delivery-partner commission payouts for a food delivery startup. The finance team wants the commission applied consistently across a growing list of delivery order records, and manually calculating it in a spreadsheet has started producing errors

# Question: 
Design a solution that uses a named function for the calculation logic and applies it across the full list using map() with a lambda. Explain why map() is more appropriate here than writing a second for loop. Then explain what filter() contributes if the finance team needs only
the records above a given threshold for an audit, and how functools.reduce() could compute the overall total in a single expression.

```
**Automating Delivery-Partner Commission Payouts Using Python**
The finance team wants to calculate commission for multiple delivery orders without making manual spreadsheet errors. Python provides map(), lambda, filter(), and functools.reduce() to automate this task.

# 1. Create a named function
First, create a function to calculate commission. Assume the commission rate is 10%.

def calculate_commission(amount):
    return amount * 0.10

- This function takes an order amount and returns 10% commission.

# 2. Apply commission using map() and lambda

Create a list of order amounts:
orders = [500, 800, 1200, 1500, 2000]

- Use map() with a lambda function:

commissions = list(
    map(lambda amount: calculate_commission(amount), orders)
)

print(commissions)

*Output:*
[50.0, 80.0, 120.0, 150.0, 200.0]


**Why use map() instead of a second for loop?**
- map() automatically applies the same function to every order.
- It reduces repetitive code.
- It makes the program shorter and easier to understand.
- It avoids manually appending each calculated value to another list.
Therefore, map() is more suitable when applying the same calculation to a large list of records.

# 3. Use filter() for auditing
Suppose the finance team wants to audit commissions greater than ₹100.
audit_records = list(
    filter(lambda commission: commission > 100, commissions)
)

print(audit_records)

*Output:*
[120.0, 150.0, 200.0]

filter() selects only those records that satisfy a given condition. It helps the finance team identify high-value commission payouts for auditing.

# 4. Use reduce() to calculate the total
The functools.reduce() function combines all commission values into one total.
- from functools import reduce

total_commission = reduce(
    lambda total, commission: total + commission,
    commissions
)

print("Total Commission:", total_commission)

*Output:*
Total Commission: 600.0

Here, reduce() adds all commission amounts and returns one final value.

# 5. Complete Python Program

- from functools import reduce

# Named function
def calculate_commission(amount):
    return amount * 0.10

# Order amounts
orders = [500, 800, 1200, 1500, 2000]

# Calculate commission using map()
commissions = list(
    map(lambda amount: calculate_commission(amount), orders)
)

print("Commissions:", commissions)

# Filter commissions above 100
audit_records = list(
    filter(lambda commission: commission > 100, commissions)
)

print("Audit Records:", audit_records)

# Calculate total using reduce()
total_commission = reduce(
    lambda total, commission: total + commission,
    commissions
)

print("Total Commission:", total_commission)

```

## Senario - 4
SCENARIO: You are designing the account model for a food delivery platform with three types of users — Customer, DeliveryPartner, and Admin — each of which needs to show a different profile summary when display_profile() is called.

# Question: 
Explain how a base class with inheritance and method overriding cleanly models this.What specific runtime problem occurs if someone writes a loop that iterates over a mixed list of
all user objects and calls the display method on each one — when that method is only defined on some subclasses and not on the base class? Then explain how you would redesign the base class so the loop never crashes, regardless of which new subclass is added in future.
Data Science  •  Python for Data Science  •  M2-A1 Page

```
**Inheritance and Method Overriding in Python**
In a food delivery platform, there are three types of users: Customer, DeliveryPartner, and Admin. Each user needs to display a different profile summary.

Python's inheritance and method overriding help us design this system efficiently.

# 1. Create a Base Class
A base class called User contains common information such as name, email, and phone number.
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


# 2. Create Child Classes Using Inheritance
Each child class inherits the properties of the User class and defines its own display_profile() method.
class Customer(User):
    def display_profile(self):
        print("Customer Profile")
        print("Name:", self.name)
        print("Email:", self.email)


class DeliveryPartner(User):
    def display_profile(self):
        print("Delivery Partner Profile")
        print("Name:", self.name)
        print("Email:", self.email)


class Admin(User):
    def display_profile(self):
        print("Admin Profile")
        print("Name:", self.name)
        print("Email:", self.email)

This is called method overriding because each child class provides its own implementation of the same method.

# 3. Runtime Problem Without a Base Class Method
Suppose we create a mixed list of users:
users = [
    Customer("Khushali", "khushali@gmail.com"),
    DeliveryPartner("Meet", "meet@gmail.com"),
    Admin("Rahul", "rahul@gmail.com")
]


*Now call the method in a loop:*
for user in users:
    user.display_profile()


If display_profile() is defined only in some subclasses and not in the base class, a new subclass that does not implement this method can cause:

Runtime error:
AttributeError: 'NewUser' object has no attribute 'display_profile'
The program crashes when it reaches an object without that method.

# 4. Redesign the Base Class to Prevent the Error
The solution is to define display_profile() in the base class itself.
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display_profile(self):
        print("User Profile")
        print("Name:", self.name)
        print("Email:", self.email)

```