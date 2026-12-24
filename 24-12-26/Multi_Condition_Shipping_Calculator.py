#Multi-Condition Shipping Calculator
order_amount = float(input("Enter Order Amount: "))

premium_member = input("Premium Member (yes/no): ").lower() == "yes"

international = input("International Order (yes/no): ").lower() == "yes"

if international:

    shipping_charge = 500

elif order_amount > 3000:

    shipping_charge = 0

elif order_amount > 1500 and premium_member:

    shipping_charge = 0

else:

    shipping_charge = 100

print("Order Amount:", order_amount)
print("Premium Member:", premium_member)
print("International:", international)
print("Shipping Charge:", shipping_charge)
