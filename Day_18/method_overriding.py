class Animal:
    def __init__(self, name):
        self.name = name
    def make_sound(self):
        print(f"{self.name} makes a generic sound.")
class Cat(Animal):
    def __init__(self, name, color ):
        super().__init__(name)
        self.color = color
    def make_sound(self):
        print(f"{self.name} says: Meow! Meow!")
cat = Cat("cat", "black")
cat.make_sound()