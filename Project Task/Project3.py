def validate_login(entered_username, entered_password):
    
    stored_username = "admin"
    stored_password = "1234"
    
    if entered_username == stored_username and entered_password == stored_password:
        return "Login Successful"
    else:
        return "Login Failed: Incorrect username or password."

print("--- System Login System ---")

user_input_name = input("Username: ").strip()
user_input_pass = input("Password: ").strip()

auth_status = validate_login(user_input_name, user_input_pass)
print(f"\n{auth_status}")