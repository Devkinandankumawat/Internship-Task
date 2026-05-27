 # This is a local variable
import secrets


def print_secret():
    secret_msg = "I am local to this function!"
    print(f"Inside the function: {secret_msg}")

print_secret()

try:
    print(secrets)
except NameError:
    print("Error: 'secret_msg' does not exist outside the function!")


# This is a global variable
company_name = "TechCorp"

def welcome_employee():
    
    print(f"Welcome to {company_name}!")

welcome_employee() 
print(f"We love {company_name}.")  