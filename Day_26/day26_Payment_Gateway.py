class CreditCardPayment:
    def __init__(self, card_number, holder_name):
        self.card_number = card_number
        self.holder_name = holder_name
    def pay(self, amount):
        print(f"Paid {amount} ETB using Credit Card ({self.card_number[-4:]})")
class TelebirrPayment:
    def __init__(self, phone_number):
        self.phone_number = phone_number
    def pay(self, amount):
        print(f"Paid {amount} ETB using Telebirr ({self.phone_number[-4:]})")
class CryptoPayment:
    def __init__(self, wallet_address):
        self.wallet_address = wallet_address
    def pay(self, amount):
        print(f"Paid {amount} ETB using Crypto ({self.wallet_address[:6]}...)")
def process_payment(payment_method, amount):
    payment_method.pay(amount)

card = CreditCardPayment("5783789949573", "abdurohman")
telebirr = TelebirrPayment("0925030248")
crypto = CryptoPayment("0x7C7656EC7ab88b098defB751B7401B5f6d8976F")
process_payment(card, 1600)
process_payment(telebirr, 400)
process_payment(crypto, 3000)