#Online Payment Transaction
wallet_balance = float(input("Enter Wallet Balance: "))
transaction_amount = float(input("Enter Transaction Amount: "))

if transaction_amount > 0 and transaction_amount <= wallet_balance:

    remaining_balance = wallet_balance - transaction_amount

    print("Transaction Successful")
    print("Remaining Balance:", remaining_balance)

else:
    print("Transaction Failed")
