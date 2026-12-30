class ShoppingCart:
    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.item = []
    def add_item(self, item_name, price):
        self.item.append({"name": item_name, "price": price})
        print(f"{item_name} added to cart.")
    def get_total(self):
        total = 0
        for item in self.item:
            price = int(item["price"])
            total += price
        return total
    def display_cart(self):
        print(f"--- Shopping Cart for {self.customer_name} ---")
        for item in self.item:
            print(f"-{item['name']}: {item['price']} ETB")
        print(f"Total Amount: {self.get_total()} ETB")

cart = ShoppingCart("abdurohman")
cart2 = ShoppingCart("Mubarek")
cart.add_item("laptop", 1200)
cart.add_item("mouse", 240)
cart.add_item("phone", 15335)
cart2.add_item("kit", 5234)
cart2.add_item("shoe", 322)
cart.display_cart()
cart2.display_cart()