import csv

transactions = []

def add_income(transactions):
    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        note = input("Enter note (optional): ")
        transactions.append({
            "type": "income",
            "amount": amount,
            "category": category,
            "note": note
        })
        print("Income added.\n")
    except ValueError:
        print("Error, please enter a valid number for amount.\n")

def add_expense(transactions):
    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        note = input("Enter note (optional): ")
        transactions.append({
            "type": "expense",
            "amount": amount,
            "category": category,
            "note": note
        })
        print("Expense added.\n")
    except ValueError:
        print("Please enter a valid number for amount.\n")

def view_balance(transactions):
    total_income = sum(t['amount'] for t in transactions if t['type'] == 'income')
    total_expense = sum(t['amount'] for t in transactions if t['type'] == 'expense')
    balance = total_income - total_expense

    print("\n=== BALANCE ===")
    print(f"Total Income   : {total_income:.2f}")
    print(f"Total Expenses : {total_expense:.2f}")
    print(f"Current Balance: {balance:.2f}\n")

def view_history(transactions):
    if not transactions:
        print("\nNo transactions yet.\n")
        return

    print("\n=== TRANSACTION HISTORY ===")
    for i, t in enumerate(transactions, start=1):
        print(f"{i}. {t['type'].capitalize()} - {t['amount']} - {t['category']} - {t['note']}")
    print()

def save_to_file(transactions, filename):
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=["type", "amount", "category", "note"])
            writer.writeheader()
            for t in transactions:
                writer.writerow(t)
        print(f"Saved to {filename}\n")
    except Exception as e:
        print(f"Error saving file: {e}\n")

def load_from_file(filename):
    try:
        with open(filename, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            loaded_transactions = []
            for row in reader:
                loaded_transactions.append({
                    "type": row["type"],
                    "amount": float(row["amount"]),
                    "category": row["category"],
                    "note": row["note"]
                })
        print(f"Loaded from {filename}\n")
        return loaded_transactions
    except FileNotFoundError:
        print("File not found.\n")
        return []
    except Exception as e:
        print(f"Error loading file: {e}\n")
        return []

def main():
    while True:
        print("=== Budget Tracker ===")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Balance")
        print("4. View History")
        print("5. Save to File")
        print("6. Load from File")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            add_income(transactions)
        elif choice == '2':
            add_expense(transactions)
        elif choice == '3':
            view_balance(transactions)
        elif choice == '4':
            view_history(transactions)
        elif choice == '5':
            filename = input("Enter filename to save (e.g., budget.csv): ")
            save_to_file(transactions, filename)
        elif choice == '6':
            filename = input("Enter filename to load (e.g., budget.csv): ")
            loaded = load_from_file(filename)
            if loaded:
                transactions.clear()
                transactions.extend(loaded)
        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.\n")

# Entry point of the script
if __name__ == "__main__":
    main()
