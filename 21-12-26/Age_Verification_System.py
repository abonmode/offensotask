#Age Verification System
birth_year = int(input("Enter Birth Year: "))
current_year = int(input("Enter Current Year: "))

age = current_year - birth_year

print("Age:", age)

if age < 0:
    print("Invalid Age")

elif age < 13:
    print("Access Level: Restricted")

elif age <= 17:
    print("Access Level: Limited Access")

else:
    print("Access Level: Full Access")
