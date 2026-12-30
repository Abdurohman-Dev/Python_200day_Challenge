class Animal:
    def __init__(self,name,species):
        self.name = name
        self.species = species
    def make_sound(self):
        print(f"{self.name} makes a sound.")
class Dog(Animal):
    def bark(self):
        print(f"{self.name} says: woof! woof!")
dog1 = Dog("Buddy", "Canine")
dog1.make_sound()
dog1.bark()