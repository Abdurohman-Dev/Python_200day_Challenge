class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def get_details(self):
        print(f"Employee Name: {self.name} | Salary: {self.salary}")
class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language
    def raise_salary(self, percentage):
        if self.programming_language == "Python":
            bonus = self.salary * (percentage / 100)
            self.salary += bonus
            print(f"{self.programming_language} developer added bounes {bonus} and New Salary is {self.salary}")
        else:
            print(f"No bones Your salary is {self.salary}")
    def get_details(self):
        print(f"Employee Name: {self.name} | Salary: {self.salary} | P.language: {self.programming_language} ")
    def code(self):
        print(f"{self.name} is coding in {self.programming_language}")
dev = Developer("abdurohman", 500000, "Python")
dev.get_details()
dev.raise_salary(35)
dev.code()
