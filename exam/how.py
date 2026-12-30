class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []
    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            print(f"grades between 0-100")
    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)
st1 = Student("abdurohman")
st1.add_grade(65)
st1.add_grade(85)
print("Average:", st1.average())