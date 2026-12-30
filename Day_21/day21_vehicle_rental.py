class Vehicle:
    def __init__(self, brand, model, daily_rate):
        self.brand = brand
        self.model = model
        self.daily_rate = daily_rate
    def calculate_rantal_cost(self, days):
        total_cost = self.daily_rate * days
        print(f"Rental cost for {days} days: {total_cost} ETB.")
    def get_details(self):
        print(f"Brand: {self.brand} | Model: {self.model} | Daily Rate: {self.daily_rate} ETB")
class Car(Vehicle):
    def __init__(self, brand, model, daily_rate, number_of_seats=5):
        super().__init__(brand, model, daily_rate)
        self.number_of_seats = number_of_seats
    def calculate_rantal_cost(self, days):
        total_cost = self.daily_rate * days
        if days > 10:
            discount = total_cost * 0.20
            total_cost -= discount
            print(f"You have received a 20% discount for renting {days} days. Total: {total_cost} ETB")
        elif days > 7:
            discount = total_cost * 0.10
            total_cost -= discount
            print(f"You have received a 10% discount for renting {days} days. Total: {total_cost}")
        else:
            print(f"No discount. Total cost for {days} days: {total_cost} ETB")
    def get_details(self):
        print(f"Brand: {self.brand} | Model: {self.model} | Seats: {self.number_of_seats} | Rental: {self.daily_rate} ETB")
class Truck(Vehicle):
    def __init__(self, brand, model, rent_per_kilometer= 150):
        super().__init__(brand, model, daily_rate= 100)
        self.rent_per_kilometer = rent_per_kilometer
    def calculate_rantal_cost(self, kilometer):
        total_cost = self.rent_per_kilometer * kilometer
        if  kilometer > 100:
            discount = total_cost * 0.20
            total_cost -= discount
            print(f"The rental fee for {kilometer}km is {total_cost} ETB (20% disocunt included).")
        elif kilometer > 0:
            print(f"The rental fee for {kilometer}km is {total_cost} ETB.")
        else:
            print(f"You have entered incorrect information!")
    def get_details(self):
        print(f"Brand: {self.brand} | Model: {self.model} | Rental: {self.rent_per_kilometer} ETB")

my_car = Vehicle("toyota", "corrola", 1500)
car2 = Car("toyota", "vitz",3000)
my_car.calculate_rantal_cost(6)
my_car.get_details()
car2.calculate_rantal_cost(8)
car2.get_details()
car3 = Truck("sinotruck", "3223")
car3.calculate_rantal_cost(400)
car3.get_details()