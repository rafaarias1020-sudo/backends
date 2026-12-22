def main():
    #1. variables
    store_daily_sales = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    days_of_week = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

    total_sales = 0.0

    #2. Ask User
    for day in range(7):
        store_daily_sales[day] = float(input("Enter the sales for " + days_of_week[day]+": "))

    #3. Calcualtions
    for amount in store_daily_sales:
        total_sales += amount


    #4. Display
    print(f"Total sales for the week: ${total_sales:.2f}")

    
main()