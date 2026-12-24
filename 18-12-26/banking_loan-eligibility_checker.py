
# Banking Loan Eligibility Checker

# Get customer details
age = int(input("Enter your age: "))

monthly_salary = int(input("Enter your monthly salary: "))

credit_score = int(input("Enter your credit score: "))

existing_emi = int(input("Enter your existing monthly EMI: "))


# Display customer details
print("\n----- Customer Details -----")
print(f"Age: {age}")
print(f"Monthly Salary: ₹{monthly_salary}")
print(f"Credit Score: {credit_score}")
print(f"Existing EMI: ₹{existing_emi}")


# Calculate 40% of monthly salary
emi_limit = monthly_salary * 0.40


# Check loan eligibility
loan_eligible = (
    age >= 21 and
    age <= 60 and
    monthly_salary >= 25000 and
    credit_score >= 700 and
    existing_emi <= emi_limit
)


# Display loan eligibility result
print("\n----- Loan Eligibility Result -----")

if loan_eligible:
    print("Loan Eligibility: Approved")
else:
    print("Loan Eligibility: Rejected")
