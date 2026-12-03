class BankAccount:
    def __init__(self,acc_no,holder_name,balance):
        self.acc_no=acc_no
        self.holder_name = holder_name
        self.balance=balance
    def add_amount(self,amount):
        self.balance+=amount
        print(amount," credited successfully")
        self.display_balance()
    def withdraw_amount(self,amount):
        if amount>self.balance:
            print("Insufficient balance")
            self.display_balance()
        else:
            self.balance-=amount
            print(amount," debited successfully")
            self.display_balance()

    def display_balance(self):
        print("Account Number: ",self.acc_no)
        print("Account Holder: ",self.holder_name)
        print("Current balance: ",self.balance)

acc1 = BankAccount(123,'AKHIL V A',100)
while True:
    print("1.View Balance\n2.Add money\n3.Withdraw Money\n4.Exit\n")
    choice = int(input("Enter your choice:"))
    match choice:
        case 1:
            acc1.display_balance()

        case 2:
            amount = int(input("Enter the amount: "))
            acc1.add_amount(amount)

        case 3:
            amount = int(input("Enter the amount: "))
            acc1.withdraw_amount(amount)

        case 4:
            exit(0)

        case _:
            print("Invalid choice..")

        




