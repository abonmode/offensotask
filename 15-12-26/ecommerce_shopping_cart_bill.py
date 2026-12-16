# E-commerce Shopping Cart bill



total_amount = int(input(f"enter the product amount:"))
quantity = int(input(f"enter the quantity:"))
discount = 10
total = (total_amount*quantity)
dis = (total * discount / 100)

final_amount = (total - dis)
print(f"The total amount:{total}")

print(f"discount:{dis}")


print(f"final amount :{final_amount}")


