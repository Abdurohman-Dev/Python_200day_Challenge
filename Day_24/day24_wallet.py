class Wallet:
    def __init__(self, owner, balance = 20):
        self.owner = owner
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Successfully deposited! {amount}")
        else:
            print(f"Invalid amount!")
class CryptoWallet(Wallet):
    def __init__(self, owner, coin_name, balance=20):
        super().__init__(owner, balance)
        self.coin_name = coin_name
    def withdraw(self, amount):
        new_balance = self.get_balance() - amount
        self.set_balance(new_balance)
        if amount <= self.get_balance():
            print(f"successfully withdraw {amount} ETB and current balance: {self.get_balance()} ETB")
        else:
            print(f"Insufficient balance! current balance is {self.get_balance()} ETB")
wa = Wallet("abdurohman", 2000)
wa.deposit(2500)
print(f"total wallet:", wa.get_balance())
cw = CryptoWallet("abdu", "bitcoin", 500)
print(f"Initial Balance:", cw.get_balance())
cw.deposit(200)
cw.withdraw(10)
cw.withdraw(700)