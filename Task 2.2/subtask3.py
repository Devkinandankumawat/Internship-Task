def greet_user(name, greeting="Hello"):
    return f"{greeting}, {name}!"

message1 = greet_user("Alice")
print(message1)  

message2 = greet_user("Bob", "Welcome")
print(message2)  