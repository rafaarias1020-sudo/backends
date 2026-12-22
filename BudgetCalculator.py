def main():

#Rafael Arias
#September 9, 2026
#ITSE-1302 -Computer Programming
#Module 2, Build your own budget calculator

#1 Variables 
    #income - 0.0
    #rent - 0.0
    #utilities - 0.0
    #groceries - 0.0 
    #transportation - 0.0
    #entertainment - 0.0
    #other - 0.0

#2 Ask user
    income = float(input("Enter your monthly income: ")) #It uses float to convert the input into decimals, and it uses input to allow users to enter the information.
    
    rent = float(input("Enter your monthly rent: ")) 
    utilities = float(input("Enter your monthly utilities cost: ")) 
    groceries = float(input("Enter your monthly groceries cost: ")) 
    transportation = float(input("Enter your monthly transportation cost: ")) 
    entertainment = float(input("Enter your monthly entertainment cost: ")) 
    other = float(input("Enter any other expenses: ")) 

#3 Calcualtion/logic
    total_expenses =rent + utilities + groceries + transportation + entertainment + other # it uses variable total_expenses to store the sum of expenses.
    remaining_balance = income - total_expenses #the variable remaining_balance allows program to store the value for the difference from income and total expenses.
    percent_income_spent = (total_expenses/income) * 100 #the variable percent_income_spent allows program store the value for the percentage of income spent. 

#4 Display
    print ("----Budget Sumary----")

    print (f"Total mothly expenses: ${total_expenses:.2f}")
    print (f"Remaining Balance: ${remaining_balance:.2f}")
    print (f"percentage of Income Spent: {percent_income_spent:.2f}%")

main()