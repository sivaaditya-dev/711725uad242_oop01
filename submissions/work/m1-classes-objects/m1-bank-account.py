class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def statement(self):
        return f"{self.owner}: {self.balance}"


acc = BankAccount("Asha")
acc.deposit(200)
print(acc.withdraw(50))   # Output: True
print(acc.withdraw(500))  # Output: False
print(acc.statement())    # Output: Asha: 150
