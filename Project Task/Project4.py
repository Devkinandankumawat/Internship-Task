def calculate_factorial(number):
    
    if number < 0:
        return "Error: Factorial is not defined for negative numbers."
    elif number == 0 or number == 1:
        return 1
    
    result = 1
    for i in range(1, number + 1):
        result *= i  
        
    return result

print("--- Factorial Calculator ---")

try:
    user_num = int(input("Enter Number: "))
    
    factorial_result = calculate_factorial(user_num)
    
    print(f"Factorial: {factorial_result}")

except ValueError:
    print("Error: Please enter a valid whole number integer.")