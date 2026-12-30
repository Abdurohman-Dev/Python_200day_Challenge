class Vehicle:
    def __init__(self, brand, model, rental_rate):
        self.brand = brand
        self.model = model
        self.__rental_rate = rental_rate
    def get_rental_rate(self):
        return self.__rental_rate
    def set_rental_rate(self, amount):
        if amount > 0:
            self.__rental_rate = amount
            print(f"rental rate change to {self.__rental_rate}")
        else:
            print(f"Invalid rate!")
    def calculate_rate_cost(self, days):
        total_cost = self.__rental_rate * days
        return total_cost
class Car(Vehicle):
    def __init__(self, brand, model, rental_rate, num_seats):
        super().__init__(brand, model, rental_rate)
        self.num_seats = num_seats
    def calculate_rate_cost(self, days):
        total_cost = self.get_rental_rate() * days
        if days > 5:
            discount = total_cost * 0.10
            total_cost -= discount
            print(f"There is a 10% discount for renting a car for {days} days. the total price is {total_cost} ETB")
        else:
            print(f"renting {days} days. the total price is {total_cost} ETB")
v1 = Vehicle("Toyota", "Corollla", 1400)
c1 = Car("Hyundai", "Elantra", 1000, 7)
v1.__rental_rate = 535
v1.set_rental_rate(1200)
print(f"actual rental:", v1.get_rental_rate())
c1.calculate_rate_cost(4)
c1.calculate_rate_cost(7)
