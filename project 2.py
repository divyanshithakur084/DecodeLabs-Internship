def expense_tracker():
    total = 0.0

    print("--- Expense Tracker ---")
    print("Enter expenses or type 'quit' to finish.\n")

    while True:
        user_input = input("Enter expense: ").strip().lower()

        if user_input in ['quit', 'exit']:
            break

        try:
            expense = float(user_input)
            if expense < 0:
                print("Expense cannot be negative.")
                continue
            
            total += expense
            print(f"Added: ₹{expense:.2f} | Current Total: ₹{total:.2f}")

        except ValueError:
            print("Invalid input! Please enter a number or 'quit'.")

    print(f"\nFINAL TOTAL SPENT: ₹{total:.2f}")

if __name__ == "__main__":
    expense_tracker()
