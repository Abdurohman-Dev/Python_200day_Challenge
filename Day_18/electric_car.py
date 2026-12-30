class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def display_info(self):
        print(f"Transport brand: {self.brand} Model: {self.model}")
class ElectricCar(Vehicle):
    def __init__(self, brand, model, battery_size = 100):
        super().__init__(brand, model)
        self.battery_size = battery_size
    def display_info(self):
        print(f"Transport brand: {self.brand} | Model: {self.model} | Battery Size: {self.battery_size}")
car1 = Vehicle("Toyota","corrola")
car2 = ElectricCar("Tesla", "RoadStar", battery_size=33)
car1.display_info()
car2.display_info()