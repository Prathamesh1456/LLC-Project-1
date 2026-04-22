import csv
import os
from datetime import datetime

FILE_NAME = "transactions.csv"


# Create CSV file if it does not exist
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Source/Category", "Amount"])


# Add income
def add_income():
    source = input("Enter income source (Salary, Gift, Freelance, etc.): ")
    try:
        amount = float(input("Enter income amount: "))
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(FILE_NAME, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, "Income", source, amount])

        print("Income added successfully.\n")
    except ValueError:
        print("Invalid amount. Please enter a number.\n")


# Add expense
def add_expense():
    category = input("Enter expense category (Food, Travel, Shopping, etc.): ")
    try:
        amount = float(input("Enter expense amount: "))
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(FILE_NAME, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, "Expense", category, amount])

        print("Expense added successfully.\n")
    except ValueError:
        print("Invalid amount. Please enter a number.\n")


# View all transactions
def view_transactions():
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            rows = list(reader)

            if len(rows) <= 1:
                print("No transactions found.\n")
                return

            print("\n========== ALL TRANSACTIONS ==========")
            for row in rows:
                print("{:<20} {:<10} {:<20} {:<10}".format(*row))
            print()
    except FileNotFoundError:
        print("No file found.\n")


# Monthly report
def monthly_report():
    month = input("Enter month to view report (YYYY-MM): ")

    total_income = 0
    total_expense = 0
    found = False

    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.DictReader(file)

            print(f"\n===== MONTHLY REPORT FOR {month} =====")
            print("{:<20} {:<10} {:<20} {:<10}".format("Date", "Type", "Source/Category", "Amount"))

            for row in reader:
                if row["Date"].startswith(month):
                    found = True
                    print("{:<20} {:<10} {:<20} {:<10}".format(
                        row["Date"], row["Type"], row["Source/Category"], row["Amount"]
                    ))

                    if row["Type"] == "Income":
                        total_income += float(row["Amount"])
                    elif row["Type"] == "Expense":
                        total_expense += float(row["Amount"])

            if not found:
                print("No records found for this month.\n")
                return

            balance = total_income - total_expense
            print("\n----- Summary -----")
            print("Total Income  :", total_income)
            print("Total Expense :", total_expense)
            print("Balance       :", balance)
            print()

    except FileNotFoundError:
        print("No file found.\n")


# Main menu
def menu():
    initialize_file()

    while True:
        print("========== EXPENSE TRACKER ==========")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Monthly Report")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            view_transactions()
        elif choice == "4":
            monthly_report()
        elif choice == "5":
            print("Exiting program... Thank you!")
            break
        else:
            print("Invalid choice. Please try again.\n")


# Run program
if __name__ == "__main__":
    menu()