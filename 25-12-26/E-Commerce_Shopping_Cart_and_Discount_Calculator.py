#E-Commerce Shopping Cart and Discount Calculator


product_count = int(input("Enter Number of Products: "))

if product_count <= 0:

    print("Invalid Product Count")

else:

    cart_total = 0

    for i in range(1, product_count + 1):

        print("\nProduct", i)

        product_name = input("Enter Product Name: ")

        price = float(input("Enter Product Price: "))

        while price <= 0:
            print("Invalid Price")
            price = float(input("Enter Price Again: "))

        quantity = int(input("Enter Quantity: "))

        while quantity <= 0:
            print("Invalid Quantity")
            quantity = int(input("Enter Quantity Again: "))

        product_total = price * quantity

        cart_total += product_total

        print("Product Name:", product_name)
        print("Product Total:", product_total)

    # Purchase discount

    if cart_total >= 10000:

        discount_percentage = 20

    elif cart_total >= 5000:

        discount_percentage = 15

    elif cart_total >= 2000:

        discount_percentage = 10

    else:

        discount_percentage = 0

    discount_amount = cart_total * discount_percentage / 100

    amount_after_discount = cart_total - discount_amount

    # Membership discount

    membership = input("Are you a Member? (yes/no): ").lower() == "yes"

    if membership:

        membership_discount = amount_after_discount * 5 / 100

    else:

        membership_discount = 0

    final_amount = amount_after_discount - membership_discount

    # Final bill

    print("\n========== SHOPPING BILL ==========")

    print("Cart Total:", cart_total)

    print("Purchase Discount:", discount_amount)

    print("Membership Discount:", membership_discount)

    print("Final Payable Amount:", final_amount)

    print("===================================")
