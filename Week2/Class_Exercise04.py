class BankAccount:
    
    def __init__(self,balance):
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount

    def withdraw(self,amount):
        if amount>self.balance:
            raise ValueError("Insufficient Balance")
        self.balance -=amount


balance1 = BankAccount(2000)

balance1.deposit(200)
balance1.deposit(10000)
balance1.withdraw(20000)
print("Current Balance:",balance1.balance)
