employee_name = "Alex"
salary = 60000
performance_rating = "Excellent"  
years_of_service = 4
department = "Sales"

bonus_percentage = 0

if performance_rating == "Excellent" or performance_rating == "Good":
    print(f"Performance qualified. Calculating bonus tier for {employee_name}...")
    

    if years_of_service >= 2:
        

        if department == "Sales":
            bonus_percentage = 0.15  # 15% Bonus 
        else:
            bonus_percentage = 0.10  # 10% Bonus 
            
    else:

        bonus_percentage = 0.05      # 5% Bonus
        
else:
    print(f"Performance review indicates 'Needs Improvement'. No bonus awarded.")
    bonus_percentage = 0.0

final_bonus = salary * bonus_percentage
print(f"--- Final Result ---")
print(f"Bonus Percentage: {bonus_percentage * 100}%")
print(f"Total Bonus Amount: ${final_bonus:,.2f}")