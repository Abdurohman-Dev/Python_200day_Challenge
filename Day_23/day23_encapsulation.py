class BankAccount:
    def __init__(self, owner, balance=433):
        self.owner = owner
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
            print(f"Balance updated to {self.__balance} ETB")
        else:
            print(f"Invalid amount! Balance cannot be negative.")
ac = BankAccount("abdurohman", 5000)
ac.__balance = 4000
print(f"Actual Balance:", ac.get_balance())
ac.set_balance(-433)
ac.set_balance(5435)