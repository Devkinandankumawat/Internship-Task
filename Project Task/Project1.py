def calculate_grade(marks):
    
    if marks < 0 or marks > 100:
        return "Invalid Marks! Please enter a value between 0 and 100."
    

    if marks >= 90:
        grade = "A+"
    elif marks >= 85:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    else:
        grade = "D"
        
    return grade

print("--- Student Grade Calculator ---")

try:
    
    user_marks = float(input("Enter the student's marks (0-100): "))
    
    
    final_grade = calculate_grade(user_marks)
    
    print(f"\nResult: For a score of {user_marks}, the grade is:  {final_grade} ")

except ValueError:
    print("Error: Invalid input! Please enter a valid numerical number.")