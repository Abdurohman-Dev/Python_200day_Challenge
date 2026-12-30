class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
    def start_engine(self):
        print(f"The engine of {self.brand} is starting... Vroom!")
class Car(Vehicle):
    def drive(self):
        print(f"The {self.brand} car is driving on the road!")

pa_car= Vehicle("Toyota","2023")
pa_car.start_engine()
my_car = Car("Tesla", 2026)
my_car.start_engine()
my_car.drive()