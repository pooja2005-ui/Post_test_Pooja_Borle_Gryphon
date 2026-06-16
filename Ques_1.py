class BankAccount:
    __balance = 10000
    def deposit(self,amount):
        self.__balance +=  amount
        print(f"new balance is {self.__balance}")

    def withdraw(self,amount):
        if amount > self.__balance:
            print("Insufficant Balance")
        else :
            self.__balance -= amount
            print(f"New amount after withdraw {self.__balance}")

    def get_balance(self):
        print(f"Current balance is {self.__balance}")

b1 = BankAccount()
b2 = BankAccount()

b1.deposit(300)
b1.withdraw(400)
b1. get_balance()

b2.deposit(500)
b2.withdraw(4)
b2.get_balance()