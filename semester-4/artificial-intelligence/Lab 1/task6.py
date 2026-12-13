#  6. Algorithm to calculate the grade of each student. 
def calculate_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
score = int(input("Enter the score of the student: "))
result = calculate_grade(score)
print("The grade of the student is", result)