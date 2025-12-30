# THis is the Object Oriented Programming Revision
# Excersie: Modeling a Bank Account

# Financial Application commonly use OOP principles.
# This is going to be simple bank account as a python class

class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited {amount}")

    def withdraw(self, amount):
        if self.__balance >= amount:
            self.__balance -= amount
            print(f"Withdrew {amount}")
        else:
            print("Insufficient funds")

    def check_balance(self):
        print(f"Balance: {self.__balance}")


acct1 = BankAccount("123456", "John Doe", 1000)
acct2 = BankAccount("2345", "Jane Smith", 500)

print(acct1.get_balance())
acct1.check_balance()
acct1.withdraw(400)
acct1.deposit(200)
acct2.withdraw(400)
acct2.deposit(200)
