def main():
    #Rafael Arias
    #ITSE-1302 Computer Programming
    #September 25, 2026
    #Student Grade Evaluator

    #1.Variables
    #exam_score = 0.0
    #attendance_perc = 0.0%

    #2.Ask the user to input
    exam_score = float(input("Enter the exam score: ")) #I created variable exam_score to store the value for exam score / used float to enter decimals
    attendance_perc = float(input("Enter the attendance percentage :")) 

    #3. Logic/Calculation
    if attendance_perc >= 75:#using a if condition to state that if attendance is greater or iqual to 75 then display the information below
        if exam_score >=90:#if exam score is greater or equal to 90 display the following below.
            print(f"Your exam score is: {exam_score:.1f}")#using foramated output to display only one decimal
            print(f"Your attendance rate is: {attendance_perc:.1f}%")
            print("Your final grade is: A ")
        elif exam_score >=80 and exam_score <90:#using logical operator 'and' to state that if both sides are treu then display the information below
            print(f"Your exam score is: {exam_score:.1f}")
            print(f"Your attendance rate is: {attendance_perc:.1f}%")
            print("Your final grade is: B ")
        elif exam_score >=70 and exam_score <80:
            print(f"Your exam score is: {exam_score:.1f}")
            print(f"Your attendance rate is: {attendance_perc:.1f}%")
            print("Your final grade is: C ")
        elif exam_score >=60 and exam_score <70:
            print(f"Your exam score is: {exam_score:.1f}")
            print(f"Your attendance rate is: {attendance_perc:.1f}%")
            print("Your final grade is: D ")
        elif exam_score <60:
            print(f"Your exam score is: {exam_score:.1f}")
            print(f"Your attendance rate is: {attendance_perc:.1f}%")
            print("Your final grade is: F ")
    else:#using else to state that if exam score and attendance does not meet the requirements then display the information below.
        print("The final grade is automatically an F.")
main()