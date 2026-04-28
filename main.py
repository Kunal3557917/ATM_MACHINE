from deposit import deposit_money
from display import display_balance
from statement import statements
from withdraw import withdraw_money



def ATM():
    while True:
            print("1. Deposit Amount")
            print("2. Withdraw Amount")
            print("3. Display Balance")
            print("4. Statements")
            print("5. Exit")
            
            choice=int(input("Enter your choice : "))
            
            if choice==1:
                result=deposit_money()
            elif choice==2:
                withdraw_money()
            elif choice==3:
                display_balance()
            elif choice==4:
                statements()
            elif choice==5:
                print("Thank You for visiting.......")
                break
            else:
                print("Please Enter Correct Choice Number")

ATM()