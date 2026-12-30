class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} USD deposited. New balance: {self.balance} USD")
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} USD withdrawn. New balance: {self.balance}")
        else:
            print(f"Insufficient funds!")
class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0,interest_rate = 0.05):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest added:{interest} USD. New balance: {self.balance}")
    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Insufficient funds!")
        elif (self.balance - amount) < 100:
                print(f"ዝቅተኛው የቀሪ ገንዘብ መጠን ከ 100 USD ማነስ የለበትም!")
        else:
            self.balance -= amount
            print(f"{amount} USD withdrawn. New balance: {self.balance}")
ac = BankAccount("abrham", 500)
ac.balance = 5000
acc2 = SavingsAccount("abdurohman", 1000000)
ac.deposit(640)
ac.withdraw(1100)
acc2.deposit(20000)
acc2.add_interest()
acc2.withdraw(1000000)
acc2.withdraw(20000)
acc2.withdraw(50923)
acc2.withdraw(50900)