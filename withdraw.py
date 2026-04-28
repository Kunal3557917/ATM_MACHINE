import utils
def withdraw_money():
    withdraw=int(input("Enter amount to withraw :"))
    date=input("Enter withdrawl date (YYYY-MM-DD) :")
    if utils.savings<withdraw:
        print("Insufficient Balance")
    else:
        message1=f"A/c debited for Rs. {withdraw} on {date} Avl Bal ₹ {utils.savings-withdraw}.."
        print(message1)
        utils.transaction.append(message1)
        utils.savings=utils.savings-withdraw
        



