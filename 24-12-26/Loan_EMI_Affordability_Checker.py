#Loan EMI Affordability Checker
salary = float(input("Enter Monthly Salary: "))

emi = float(input("Enter Proposed EMI: "))

if salary > 0 and emi > 0:

    emi_percentage = (emi / salary) * 100

    print("EMI Percentage:", emi_percentage, "%")

    if emi_percentage <= 40:

        print("Loan Affordability: Affordable")

    else:

        print("Loan Affordability: Not Affordable")

else:

    print("Invalid Salary or EMI")
