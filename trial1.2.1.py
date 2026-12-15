#online food delevery bill



food_amount = int(input("enter the food amount:"))
distance = float(input("Enter the distance:"))


print(f"food amount is :{food_amount}")

if (distance <= 5):
    charge =30
else:
    charge =30 +(distance -5)*10
    final_amount = (food_amount + charge)
    
    print(f"the final amount is :{final_amount} ")
    
    
    print(f"the devery charge is :{charge}")