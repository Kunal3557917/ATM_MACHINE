import utils
def deposit_money():
    date=input("Enter deposit date (YYYY-MM-DD) :").strip()
    amt=int(input("Enter amount to deposit :"))
    utils.savings=utils.savings+amt
    message=f"Credited for ₹ {amt} on {date} . Avl Bal ₹ {utils.savings}"
    print(message)
    utils.transaction.append(message)
    

