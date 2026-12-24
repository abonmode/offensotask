#Electricity Bill Calculator
units = int(input("Enter Units: "))

if units <= 100:
    bill = units * 2

elif units <= 200:
    bill = (100 * 2) + (units - 100) * 3

else:
    bill = (100 * 2) + (100 * 3) + (units - 200) * 5

print("Electricity Units:", units)
print("Total Bill:", bill)
