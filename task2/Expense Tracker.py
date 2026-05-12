# EXPENSE TRACKER #
total = 0    # accumulator to store total expenses

print("Welcome to the Expense Tracker")
print("Enter your expense one by one. Type 'done' when finished.")
print("Type 'done' to finish \n" )

while True:
    user_input = input("Enter expense amount: ")
    if user_input.lower() == 'done':
        break
    try:
        expense = float(user_input)  # convert input to float
        total += expense  # add to total
        print(f"Added: ${expense:.2f} | Current Total: ${total:.2f}")
    except ValueError:
        print("Invalid input. Please enter a valid number or 'done'.")

print(f"Total expenses: ${total:.2f}")
