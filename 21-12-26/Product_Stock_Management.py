#Product Stock Management
available_stock = int(input("Available Stock: "))
requested_quantity = int(input("Requested Quantity: "))

if requested_quantity <= 0:

    print("Invalid Quantity")

elif requested_quantity > available_stock:

    print("Insufficient Stock")

else:

    remaining_stock = available_stock - requested_quantity

    print("Order Confirmed")
    print("Remaining Stock:", remaining_stock)
