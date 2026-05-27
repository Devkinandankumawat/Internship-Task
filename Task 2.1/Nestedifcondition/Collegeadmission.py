age = int(input("Enter the age:"))
marks = int(input("Enter the marks:"))

if age >= 17:
    print("Age criteria met. Checking academic marks...")
    if marks >= 70:
        print("Congratulations! You are eligible for college admission.")
    else:
        print("Admission Denied: Your marks are below the required 70%.")

else:
    print("Admission Denied: You do not meet the minimum age requirement (17+).")