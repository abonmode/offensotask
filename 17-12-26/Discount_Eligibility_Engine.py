
# Discount Eligibility Engine

# Get customer details
purchase_amount = int(input("Enter the purchase amount: "))

premium_member = input("Are you a premium member? (yes/no): ").lower() == "yes"

coupon_code = int(input("Enter the coupon code: "))

# Valid coupon
coupon = 4321

# Check coupon availability
coupon_available = coupon_code == coupon

# Display customer details
print("\n----- Customer Details -----")
print(f"Purchase Amount: ₹{purchase_amount}")
print(f"Premium Member: {premium_member}")
print(f"Coupon Available: {coupon_available}")

# Check discount eligibility
discount_eligible = (purchase_amount > 2000 and premium_member) or coupon_available

# Display result
print("\n----- Discount Result -----")

if discount_eligible:
    print("Congratulations! You are eligible for a discount.")
else:
    print("Sorry! You are not eligible for a discount.")
