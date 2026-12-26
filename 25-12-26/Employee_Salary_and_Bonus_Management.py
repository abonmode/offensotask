#Employee Salary and Bonus Management


for i in range(1, 6):

    print("\nEmployee", i)

    name = input("Enter Employee Name: ")

    salary = float(input("Enter Basic Salary: "))

    experience = int(input("Enter Years of Experience: "))

    while experience < 0:
        print("Invalid Experience")
        experience = int(input("Enter Experience Again: "))

    rating = int(input("Enter Performance Rating (1-5): "))

    while rating < 1 or rating > 5:
        print("Invalid Rating")
        rating = int(input("Enter Rating Again (1-5): "))

    if rating >= 4:

        if experience >= 10:
            bonus_percentage = 20

        elif experience >= 5:
            bonus_percentage = 15

        else:
            bonus_percentage = 10

    elif rating == 3:

        bonus_percentage = 5

    else:

        bonus_percentage = 0

    bonus_amount = salary * bonus_percentage / 100

    final_salary = salary + bonus_amount

    print("\n----- Employee Salary Details -----")

    print("Employee Name:", name)
    print("Basic Salary:", salary)
    print("Bonus Percentage:", bonus_percentage, "%")
    print("Bonus Amount:", bonus_amount)
    print("Final Salary:", final_salary)

    print("-----------------------------------")
