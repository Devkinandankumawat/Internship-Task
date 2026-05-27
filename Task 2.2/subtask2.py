def calculate_total(price, tax_rate):
    tax_amount = price * tax_rate
    total = price + tax_amount
    return total

final_bill = calculate_total(100, 0.08)
print(f"The final bill is: {final_bill}")


