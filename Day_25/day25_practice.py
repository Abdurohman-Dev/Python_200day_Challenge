class Animal:
    def sound(self):
        print("Some generic sound")
class Dog(Animal):
    def sound(self):
        print(f"Woof!")
class Cat(Animal):
    def sound(self):
        print(f"Meow!")
animals = [Dog(), Cat()]
for a in animals:
    a.sound()