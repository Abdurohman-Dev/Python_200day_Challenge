# class Notification:
#     def __init__(self, recipient):
#         self.recipient = recipient
#     def send(self):
#         print("Sending generic notification!")
# class EmailNotification(Notification):
#     def __init__(self, recipient, subject):
#         super().__init__(recipient)
#         self.subject = subject
#     def send(self):
#         print(f"Sending email to {self.recipient} with subject: {self.subject}")
# class SMSNotification(Notification):
#     def __init__(self, recipient, phone_number):
#         super().__init__(recipient)
#         self.phone_number = phone_number
#     def send(self):
#         print(f"Sending SMS to {self.phone_number} ({self.recipient})")
# email = EmailNotification("abdurohman", "Welcome to OOP!")
# sms = SMSNotification("abrham", "0943287244")
# notification = [email, sms

# ]
# for n in notification:
#     n.send()

class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.__balance = 0
    @property
    def balance(self):
        return self.__balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be postive")
        self.__balance += amount
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw must be postive")
        if amount > self.__balance:
            raise ValueError("Insufficient balance")
        self.__balance -= amount
class SavingsAccount(BankAccount):
    def __init__(self, owner, interest_rate = 24):
        super().__init__(owner)
        self.interest_rate = interest_rate
    def add_interest(self):
        interest = self.balance * (self.interest_rate/100)
        self.deposit(interest)
        return self.balance
    def withdraw(self, amount):
        if self.balance - amount < 100:
            raise ValueError("balance must be  at least 100 ETB")
        super().withdraw(amount)
acc = SavingsAccount("abdurohman")
acc.deposit(5888)
acc.add_interest()
print(acc.balance)
acc.withdraw(4324)
try:
    acc.withdraw(5436)
except ValueError as e:
    print(f"Error: {e}")
acc.deposit(3000)
acc.withdraw(5436)
print(f" {round(acc.balance,2)}")