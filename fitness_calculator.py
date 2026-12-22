#Rafael Arias
#ITSE-1302 2001 1 Computer Programming
#Nov 1, 2026
#Module 5 - Health and Fitness

def display_greetings():
    print("Welcome to the Health & Fitness Tracker!")


def convert_minutes_to_hours(minutes):
     return minutes / 60

def calculate_calories(met, weight, hours):#Storing the formula to get the MET, in this variable
    return met * weight * hours

def convert_lb_to_kg(pounds):
    kilograms = pounds / 2.2
    return kilograms

def getMET():#storing the chosen activity by the user in this variable 
    print("Select one avtivity choice below:")
    print("1.Running\n2.Bicycling\n3.Walking")
    activity_choice = int(input("Enter the number of your chosen activity: "))

    if activity_choice == 1:#matching the number of activity with the MET number
        return 9.8, "Running"
    elif activity_choice == 2:
        return 7.5, "Bicycling"
    elif activity_choice == 3:
        return 3.8, "Walking"
    else:
        return -1



def main():
        display_greetings()
        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        weight = float(input("Enter your weight in kilograms: "))


        met, activity_choice = getMET()#Pulling the information from funtion getMET to store it in this two variables

        minutes = float(input("Enter your time in minutes: "))
        hours = convert_minutes_to_hours(minutes)

        calories = calculate_calories(met, hours, weight)

        print("--------------------------------")
        print(f"Fitness Summary for {name}")
        print("--------------------------------")

        print(f"Age: {age}")
        print(f"Weight: {weight:.1f}")
        print(f"Activity: {activity_choice}")
        print(f"Duration: {minutes} minutes")

        print(f"Estimated Calories Burned: {calories:.2f}kcal")


main()