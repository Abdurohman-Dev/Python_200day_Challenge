class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    def get_details(self):
        print(f"Product: {self.name} | Price: {self.price} ETB")
class Electronics(Product):
    def __init__(self, name, price, warranty_years):
        super().__init__(name, price)
        self.warranty_years = warranty_years
    def get_details(self,):
        response = "Handle your itmes carefully as our company does not provide warranties longer than two yers."
        if self.warranty_years > 0 and self.warranty_years < 2:
            add_price = self.price * (20 / 100)
            self.price += add_price
            print(f"Product: {self.name} | Price: {self.price} ETB | Warranty years: {self.warranty_years}")
        elif self.warranty_years == 2:
            add_price = self.price * (35 / 100)
            self.price += add_price
            print(f"Product: {self.name} | Price: {self.price} ETB | Warranty years: {self.warranty_years}")
        elif self.warranty_years > 2:
            print(f"Product: {self.name} | Price: {self.price} ETB | Warranty years: {response}")
    def apply_discount(self, percent):
        discount = self.price * (percent / 100)
        self.price -= discount
        print(f"Product: {self.name} | New Price: {self.price} | Warranty years: {self.warranty_years}")
    def extend_warranty(self, years):
        if self.warranty_years > 0:
            self.warranty_years += years
            print(f"የዋስትና ጊዜው {years} አመት ተጨምሯል አሁን ያለዎ የዋስትና ጊዜ {self.warranty_years} ነው።")
        else:
            print(f"It has no warranty period, use it with care.")

ele = Electronics("Laptop", 30000, 2)
ele2 = Electronics("Phone", 17000, 1)
ele.get_details()
ele2.get_details()
ele.apply_discount(15)
ele2.extend_warranty(1)
ele2.get_details()
ele2.apply_discount(25)