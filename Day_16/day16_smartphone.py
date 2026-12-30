class Smartphone:
    def __init__(self, brand, battery_level = 100):
        self.brand = brand
        self.battery_level = battery_level
    def use_app(self, app_name, battery_cost):
        if self.battery_level >= battery_cost:
            self.battery_level -= battery_cost
            print(f"Using {app_name} {battery_cost}% Battery left: {self.battery_level}%")
        else:
            print(f"Not enough battery to use {app_name}! Please charge.")
    def charge(self,amount):
        self.battery_level = self.battery_level + amount
        if self.battery_level > 100:
            self.battery_level = 100
        print(f"Phone Charged! Current battery: {self.battery_level}")
phone = Smartphone("Samsung",)
phone.use_app("gemini", 29)
phone.use_app("YouTube", 15)
phone.charge(95)
phone.use_app("YouTube", 55)
phone.use_app("game", 60)
phone.use_app("gemini", 45)