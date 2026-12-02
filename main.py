class Account:
    def init(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def transfer(self, other, amount):
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            other.balance += amount
            return True
        print("Недостаточно средств")
        return False

    def str(self):
        return f"Счёт {self.owner}: {self.balance} руб."


acc1 = Account("Анна", 1000)
acc2 = Account("Борис", 500)

acc1.transfer(acc2, 300)

print(acc1)
print(acc2)