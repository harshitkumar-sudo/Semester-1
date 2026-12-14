class insufficinetBalanceError(Exception):
    pass

class BankAccount:
    def __init__(self, account_number, account_holder, balance):
        self.account_number = account_number
        self.holder_name = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance is {self.balance}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance is {self.balance}.")
        else:
            raise insufficinetBalanceError("Insufficient balance for withdrawal.")

c1 = BankAccount("123456", "John Doe", 1000)
c1.deposit(500)

try:
    c1.withdraw(10000)
except insufficinetBalanceError as e:
    print("Error: ", e)


