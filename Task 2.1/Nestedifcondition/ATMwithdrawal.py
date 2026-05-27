correct_pin = "1234"
account_balance = 5000     
atm_cash_reserve = 10000   


entered_pin = "1234"
withdrawal_amount = 2000


if entered_pin == correct_pin:
    print("PIN verified successfully.")
    

    if withdrawal_amount <= account_balance:
        

        if withdrawal_amount <= atm_cash_reserve:
            print(" Processing transaction...")
            account_balance -= withdrawal_amount
            print(f"Success! Please take your cash. Remaining balance: ${account_balance}")
        else:
            print("Transaction Failed: ATM machine is short on cash.")
            
    else:
        print("Transaction Failed: Insufficient funds in your account.")
        
else:
    print("Transaction Failed: Incorrect PIN.")