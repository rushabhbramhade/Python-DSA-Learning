"""Object-oriented programming: classes, methods and inheritance."""


class BankAccount:
    """A small bank account with deposit and withdrawal operations."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount
        return self.balance

    def __str__(self):
        return f"{self.owner}: {self.balance:.2f}"


class SavingsAccount(BankAccount):
    """An account that can earn interest."""

    def add_interest(self, rate):
        self.balance += self.balance * rate
        return self.balance


account = BankAccount("Rushabh", 100)
account.deposit(50)
account.withdraw(30)
print(account)

savings = SavingsAccount("Rushabh", 1000)
savings.add_interest(0.05)
print(savings)

assert account.balance == 120
assert savings.balance == 1050

# TODO: add a `transaction_history` list and record every deposit and withdrawal.
