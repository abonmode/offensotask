
# Ride Booking Eligibility

age = int(input("Enter your age: "))

payment_method = input("Enter valid payment method (yes/no): ").lower() == "yes"

account = input("Is your account verified (yes/no): ").lower() == "yes"

# Display customer details
print("\n----- Customer Details -----")
print(f"Age: {age}")
print(f"Payment Verified: {payment_method}")
print(f"Account Verified: {account}")

# Check all three conditions
validone = age >= 18 and payment_method and account

# Display booking status
print("\n----- Ride Booking Status -----")

if validone:
    print("Ride Booking Status: Allowed")
    print("Reason: All conditions satisfied.")

else:
    print("Ride Booking Status: Not Allowed")

    if age < 18:
        print("Reason: Customer must be at least 18 years old.")

    elif not payment_method:
        print("Reason: Payment verification pending.")

    elif not account:
        print("Reason: Account verification pending.")
