def main():
    #Rafael Arias
    #ITSE-1302 2001 1 Computer Programming
    #Oct 16, 2026
    #Module 4: Water Usage Analyzer


    #1.Variables
    bill = 0.0
    total_months = 0
    total = 0.0
    average = 0.0
    highest = 0.0
    lowest = 0.0
    total_months = 0
    
    #2.Ask for the number of years
    years = int(input("How many years?: ")) #Used the variable year to store the number of years entered by user. and used int to convert it to a whole number.
    #For Loop
    for year in range(1, years + 1): 
        print("Year", year)
        for month in range(1,13):
            bill = float(input(f"Enter water bill for month {month}: ")) #Enter float to convert the number entered by user to a decimal.
            #Input Validation
            while bill < 0: #Include input validation to reject water bills less than 0.
                print("Invalid amount. Water bill cannot be negative.")
                bill = float(input("Enter water bill again: ")) #Give user another chance to enter a valid number.
            if total_months == 0: #Use variables to track the highest and lowest bills.
                highest = bill
                lowest = bill
            if bill > highest:
                highest = bill
            if bill < lowest:
                lowest = bill
            #4.Calculations Accumulator to get the total
            total += bill
            #go to the next month
            total_months += 1

    average = total/total_months
    #5.Display
    print("////////Summary////////")
    print(f"Total number of month: {total_months:.0f}")
    print(f"Total water bill: ${total:.2f}")
    print(f"Average monthly water bill: ${average:.2f}")
    print(f"Highest water bill: ${highest:.2f}")
    print(f"Lowest water bill: ${lowest:.2f}")

main()