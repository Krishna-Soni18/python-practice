print("===================================")
print("          EXPENSE TRACKER")
print("===================================")

expenses = []

budget = float(input("Enter your monthly budget: ₹"))

while True:

    print("\n----------- MENU -----------")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Show Total Expenses")
    print("4. Category-wise Report")
    print("5. Budget Status")
    print("6. Exit")
    print("----------------------------")

    choice = input("Enter your choice: ")

    # ADD EXPENSE
    if choice == "1":

        date = input("Enter date (DD-MM-YYYY): ")
        name = input("Enter expense name: ")
        category = input("Enter category: ")
        amount = float(input("Enter amount: ₹"))

        expense = {
            "date": date,
            "name": name,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("\nExpense added successfully! ✅")

    # VIEW EXPENSES
    elif choice == "2":

        if len(expenses) == 0:
            print("\nNo expenses found.")

        else:
            print("\n========== ALL EXPENSES ==========")

            for expense in expenses:
                print("Date:", expense["date"])
                print("Name:", expense["name"])
                print("Category:", expense["category"])
                print("Amount: ₹", expense["amount"])
                print("----------------------------------")

    # TOTAL EXPENSE
    elif choice == "3":

        total = 0

        for expense in expenses:
            total = total + expense["amount"]

        print("\nTotal Expenses: ₹", total)

    # CATEGORY-WISE REPORT
    elif choice == "4":

        if len(expenses) == 0:
            print("\nNo expenses found.")

        else:
            categories = {}

            for expense in expenses:

                category = expense["category"]
                amount = expense["amount"]

                if category in categories:
                    categories[category] = categories[category] + amount
                else:
                    categories[category] = amount

            print("\n====== CATEGORY-WISE REPORT ======")

            for category, amount in categories.items():
                print(category, ": ₹", amount)

    # BUDGET STATUS
    elif choice == "5":

        total = 0

        for expense in expenses:
            total = total + expense["amount"]

        remaining = budget - total

        print("\n========== BUDGET STATUS ==========")
        print("Monthly Budget: ₹", budget)
        print("Total Expenses: ₹", total)
        print("Remaining: ₹", remaining)

        if total > budget:
            print("⚠️ Budget Exceeded!")

        elif total == budget:
            print("⚠️ Your budget is completely used.")

        else:
            print("✅ You are within your budget.")

    # EXIT
    elif choice == "6":

        print("\nThank you for using Expense Tracker! 😊")
        break

    else:
        print("\nInvalid choice! Please try again.")
