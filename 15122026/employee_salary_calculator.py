#Employee Salary Calculator


salary =float(input("Enter the salary:"))




if salary >= 50000 : 
    bonus = salary*0.20
    
elif salary >=30000:
    bonus = salary * 0.10
    
    
else:
    bonus = salary*0.05
    
total = salary + bonus

print(f"salary:${salary}")

print(f"Bonus:${bonus}")

print(f"Total:${total}")


   

    
    