class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.balance = balance
    def display_balance(self):
        print(f"Dear {self.account_holder} Your Current balance: {self.balance} ETB")
    def deposit(self,amount):
        self.balance = amount + self.balance
        print(f"Dear {self.account_holder} success you deposit {amount} your current balance is {self.balance} ")
    def withdraw(self,amount):
        if amount <= self.balance:
                self.balance = self.balance - amount
                print(f"Dear {self.account_holder} success withdraw {amount} your current balance is {self.balance}")
        else:
            print(f"Insufficient funds! withdraw your current balance is {self.balance}")

account1 = BankAccount("abdurohman", 3999)
account2 = BankAccount("abrham", 3422)
account1.display_balance()
account1.deposit(4543)
account1.withdraw(10000)
account1.display_balance()
account1.deposit(5432)
account1.withdraw(10000)