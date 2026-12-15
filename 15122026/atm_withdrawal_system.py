# ATM Withdrawal System

account_balance = float(input(f"Enter the account Balance:"))

withdrawal_amount =float(input(f"Entert the withdrawal amount:"))

if withdrawal_amount <= 0:
    print("invalid withdrawal amount")
    
elif withdrawal_amount % 100!=0:
    print("withdrawal amount must be a multiple of 100")
    
elif withdrawal_amount > account_balance:
    print("insufficient account balace")
    
else:
    account_balance = account_balance - withdrawal_amount
    
    print("witdrawal successfull")
    print(f"withdrawal amount:{withdrawal_amount}")    
    print(f"remaining balance:{account_balance}")
    