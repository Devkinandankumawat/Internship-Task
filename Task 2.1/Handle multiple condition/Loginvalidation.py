saved_user = "admin"
saved_pass = "secret123"
account_locked = False

input_user = "admin"
input_pass = "secret123"

print("--- Processing Login ---")

if not account_locked:
    

    if input_user == saved_user and input_pass == saved_pass:
        print("Login Successful! Welcome to your dashboard. ")
    else:
        print("Login Failed: Incorrect username or password. ")
        
else:
    print("Access Denied: This account is currently locked. ")