#The Discount Calculation Trap
price = float(input("Enter Product Price: "))

discount = float(input("Enter Discount Percentage: "))

discount_amount = discount / 100 * price

final_price = price - discount_amount

print("Original Price:", price)
print("Discount Amount:", discount_amount)
print("Final Price:", final_price)
