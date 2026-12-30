class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary
    def display_info(self):
        print(f"Employee Name: {self.name} | Position: {self.position} | Salary: {self.salary} USD ")
    def give_raise(self, percntage):
        raisee = self.salary * (percntage / 100)
        self.salary += raisee
        print(f"Employee Name: {self.name} | Position: {self.position} | New Salary: {self.salary} USD")
emp1 = Employee("Abdurohman", "Develper", 38000)
emp2 = Employee("abrham", "Geologist", 2000)
emp1.display_info()
emp2.display_info()
emp1.give_raise(45)
emp2.give_raise(35)