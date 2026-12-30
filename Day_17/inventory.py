class Inventory:
    def __init__(self,store_name):
        self.store_name = store_name
        self.items = {}
    def add_item(self,item_name, quantity):
        if item_name in self.items:
            self.items[item_name] += quantity
            print(f"{item_name} is added")
        else:
            self.items[item_name] = quantity
            print(f"{item_name} is added")
    def sell_item(self,item_name,sell_qun):
        if item_name  not in self.items:
            print(f"{item_name} በሱቅ ውስጥ የለም!")
        elif self.items[item_name] < sell_qun:
            print(f"Not enough stock!")
        else:
            self.items[item_name] -= sell_qun
            print(f"PAID!")
    def display_inventory(self):
        print(f"--- Inventory for {self.store_name} ---")
        for item_name, quantity in self.items.items():
            print(f"-{item_name}: {quantity} in stock")

sto1 = Inventory("mini market")
sto2 = Inventory("aliya")
sto1.add_item("biscut", 53)
sto1.sell_item("biscut",64)
sto1.add_item("biscut", 23)
sto1.sell_item("biscut",64)

sto1.display_inventory()