class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount
        print(f"desposited {amount}$. new balance: {self.balance}$")
    def withdraw(self,amount):
        self.balance -= amount
        print(f"withdrawed {amount}$. new balance: {self.balance}$")

acc = BankAccount("RANA")
acc.deposit(500)
acc.withdraw(200)
print(acc.balance)