def convert_celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * (9 / 5)) + 32
    return fahrenheit

print("--- Temperature Converter ---")

try:
    
    celsius_input = float(input("Enter Temperature in Celsius: "))
    
    
    fahrenheit_output = convert_celsius_to_fahrenheit(celsius_input)
    
    
    print(f"Temperature in Fahrenheit: {fahrenheit_output:.1f}°F")

except ValueError:
    print("Error: Please enter a valid numerical temperature value.")