applicant_name = "Rahul"
credit_score = 720
monthly_income = 4500.00
employment_status = "Employed"  
existing_monthly_debt = 900.00
has_cosigner = False
down_payment_percentage = 15  

print(f"=== PROCESSING LOAN APPLICATION FOR: {applicant_name} ===")


if credit_score >= 650 and monthly_income >= 3000.00 and (employment_status == "Employed" or employment_status == "Self-Employed"):
    print(" Step 1 Passed: Core financial requirements met.")
    

    debt_to_income_ratio = existing_monthly_debt / monthly_income
    
    if debt_to_income_ratio <= 0.40:
        print(f" Step 2 Passed: Debt Ratio is safe ({debt_to_income_ratio * 100:.1f}%).")
        
        
        if credit_score >= 750:
            tier = "Excellent Tier"
            interest_rate = "3.5%"
        elif credit_score >= 700:
            tier = "Good Tier"
            interest_rate = "4.5%"
        else:
            tier = "Fair Tier"
            interest_rate = "6.0%"
            
        print(f"\n CONGRATULATIONS! Loan Pre-Approved.")
        print(f"Assigned Tier: {tier}")
        print(f"Offered Interest Rate: {interest_rate}")
        
    else:
        print(f" Step 2 Failed: Debt-to-Income ratio too high ({debt_to_income_ratio * 100:.1f}%). Maximum allowed is 40%.")


else:
    print(" Core parameters rejected. Testing fallback safety nets...")
    
    # Check if a Co-signer or a High Down Payment saves the application
    if has_cosigner == True:
        print(" Override Approved: Co-signer guarantee accepted. Proceeding to manual review.")
    elif credit_score < 650 and down_payment_percentage >= 20:
        print(f" Override Approved: High down payment ({down_payment_percentage}%) offsets low credit risk.")
    else:
        print("\n APPLICATION DENIED: Minimum baseline criteria not met and no safety overrides present.")