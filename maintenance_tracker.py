import math

def add_exp(description, amount_text): #file save
    description = description.strip()
    if description == "" or "|" in description:
        print("Enter a description without the | character.")
        return
    try:
        amount = float(amount_text)#Converting string to number.
    except ValueError:
        print("Enter a numeric amount.")
        return
    if not math.isfinite(amount) or amount <= 0: #input validation for numbers only and greater or iqual to zero.
        print("Enter an amount greater than zero.")
        return    
    try:
        with open("expenses.txt", "a") as file:
            file.write(f"{description}|{amount}\n")
    except OSError:
        print("Could not save the expense.")
        return    
    print("Expense saved")
   
def load_exp():  #file open
    expenses = []  #list
    with open("expenses.txt", "r") as file:
        for line in file:
            line = line.strip()
            if line == "": #if the line is blank then continue
                continue
            try:
                description, amount_text = line.split("|")
                description = description.strip()
                amount = float(amount_text)
            except ValueError:
                continue
            if not description or not math.isfinite(amount) or amount <= 0:
                continue
            expenses.append((description, amount))#Add more expenses to the file.
    return expenses #return your list of expenses
   
def view_exp():
    try:
        expenses = load_exp()
    except FileNotFoundError:
        expenses = []
    except OSError:
        print("Could not load expenses.")
        return

    print("\nRecorded Expenses")
    total = 0
    for description, amount in expenses:
        print(f"{description} - ${amount:.2f}")
        total += amount
    print(f"Number of valid expenses: {len(expenses)}")
    print(f"Total cost: ${total:.2f}")


def save_summary():
    try:
        expenses = load_exp()
    except FileNotFoundError:
        expenses = []
    except OSError:
        print("Could not load expenses.")
        return

    total = 0
    try:
        with open("expense_summary.txt", "w") as file:#Creates a file "expenses_summary.txt"
            file.write("Community Center Maintenance Expense Summary\n") #write content in the "" into the text file.
            file.write("-" * 44 + "\n") #write content in "" and multiplies it by 44 to create a long line.
            for description, amount in expenses:
                file.write(f"{description} - ${amount:.2f}\n")
                total += amount #Adds up all the amounts
            file.write(f"\nNumber of valid expenses: {len(expenses)}\n")#write the number of expenses.
            file.write(f"Total cost: ${total:.2f}\n")#write the total..
    except OSError:
        print("Could not save the summary.")
        return
    print("Expense summary saved to expense_summary.txt.")#Display a message.


def main():
    while True:
        print("\nCommunity Center Maintenance Expense Tracker")#Displaying the manu with four choices.
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Save an expense summary")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            description = input("Enter the expense description: ")
            amount_text = input("Enter an amount: ")
            add_exp(description, amount_text)
        elif choice == "2":
            view_exp()
        elif choice == "3":
            save_summary()
        elif choice == "4":
            print("Goodbye!")
            break
        else: #invalidating any number different than 1,2,3, and 4.
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
