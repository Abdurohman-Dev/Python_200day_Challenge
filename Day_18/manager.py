class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_info(self):
        print(f"Name: {self.name} | Age: {self.age}")
class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary = salary
    def display_info(self):
        print(f"Name: {self.name} | Age: {self.age} | Salary: {self.salary}")
class Manager(Employee):
    def __init__(self, name, age, salary, department):
        super().__init__(name, age, salary)
        self.department = department
    def display_info(self):
        print(f"Name: {self.name} | Age: {self.age} | Salary: {self.salary} | Department: {self.department}")
    def hire_employee(self,emp_name):
        print(f"{self.name} hired {emp_name}")

p = Person("mohammed", 75)
p.display_info()
em = Employee("ali", 50 , 50000)
em.display_info()
mgr = Manager("Abdurohman", 21, 100000, "Computer Science")
mgr.display_info()
mgr.hire_employee("yohannis")