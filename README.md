**Overview**
For this assessment, I built a Personal Expense Tracker using Python. The program runs in the terminal and lets users add expenses, view them, set a monthly budget, and save or load data from a CSV file. I used only Python's built-in libraries - no external packages were needed.

**How the Program Works**
When the program starts, it automatically loads any previously saved expenses from a file called expenses.csv. The user is then shown a menu with the following options:
•	Add Expense
•	View Expenses
•	Set Monthly Budget
•	Track Budget
•	Save Expenses
•	Exit
The user types a number to choose an option. The program keeps running until the user selects Exit, at which point the data is saved automatically.

Features Implemented
Adding an Expense
The program asks the user to enter a date (in YYYY-MM-DD format), a category (like Food or Travel), the amount spent, and a short description. Each entry is stored as a dictionary inside a list. If the user enters an invalid date or a non-numeric amount, the program asks again instead of crashing.
Viewing Expenses
The view function loops through all saved expenses and prints them in a neat table format showing the date, category, amount, and description. If any entry is missing a required field, it is skipped and the user is informed.
Budget Tracking
The user can set a monthly budget by entering a number. The program then adds up all expenses and compares the total to the budget. If the total exceeds the budget, it displays a warning message. If the user is still within budget, it shows how much is remaining. A breakdown of spending per category is also shown.
Saving and Loading
Expenses are saved to a CSV file using Python's built-in csv module. The file has a header row with columns: date, category, amount, and description. When the program starts next time, it reads this file and loads all the previous entries back into the list automatically.

**What I Learned**
This project helped me understand how to work with lists of dictionaries to store structured data, how to read and write CSV files using Python, and how to build a simple menu-driven program with a loop. I also practised input validation to make the program handle incorrect inputs without breaking.

**How to Run**
Run the following command in the terminal:
    python expense_tracker.py
Python 3 is required. No additional libraries need to be installed.
