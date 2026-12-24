#Nested Logical Conditions
amount = float(input("Enter Transaction Amount: "))

is_verified = input("Account Verified (yes/no): ").lower() == "yes"

is_suspicious = input("Suspicious Transaction (yes/no): ").lower() == "yes"

if amount > 10000 and (not is_verified or is_suspicious):

    print("Transaction Flagged")

else:

    print("Transaction Approved")
