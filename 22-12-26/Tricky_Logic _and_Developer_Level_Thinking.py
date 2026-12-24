#Tricky Logic and Developer-Level Thinking
amount = float(input("Enter Purchase Amount: "))

is_premium = input("Premium Member (yes/no): ").lower() == "yes"

coupon = input("Enter Coupon Code: ")

result = (amount > 1000 and is_premium) or coupon == "WELCOME"

print("Coupon Valid:", result)

if result:
    print("Discount Approved")
else:
    print("Discount Not Approved")
