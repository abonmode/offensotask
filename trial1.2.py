#online food delevery bill


food_amount =int(input("Enter the food amount: "))

distance =float(input("Enter the Distance to delivery:"))


if distance <= 5:
    charge =30
    
else:
    charge =30 + (distance - 5)*10
    
print(f"Delivery charge :{charge}")

final_amount = (food_amount + charge)

print(f"Final Amount is :{final_amount}")

