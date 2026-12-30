class Car:
    def __init__(self, brand, model, year, is_running = False):
        self.brand = brand
        self.model = model
        self.year = year
        self.is_running = False
    def display_car_info(self):
        print(f"Brand: {self.brand} | Model: {self.model} | created_at: {self.year}")
    def start_engine(self):
        if not self.is_running:
            self.is_running = True
            print(f"The engine of {self.brand} {self.model} is now running!")
        else:
            print(f"The engine of {self.brand} {self.model} is ALREADY running!")
    def get_age(self, current_year):
        age = current_year - self.year
        return age
    def stop_engine(self):
        if self.is_running:
            self.is_running = False
            print(f"The engine of {self.brand} {self.model} has stopped.")
        else:
            print(f"The engine is Already off.")
car1 = Car("Toyota", "corrola", 1999)
car1.display_car_info()
car1.start_engine()
car1.start_engine()
car1.stop_engine()
car1.stop_engine()
car1_age= car1.get_age(2026)
print(f"The {car1.brand} is {car1_age} years old.")
car = Car("Tesla", "Roadstar", 2026)
car.display_car_info()
car.start_engine()
car.stop_engine()
car.start_engine()
car_age= car.get_age(2026)
print(f"The {car.brand} is {car_age} years old.")