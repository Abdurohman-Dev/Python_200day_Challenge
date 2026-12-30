class Student:
    def __init__(self,name):
        self.name = name
        self.grades = []
    def add_grade(self,grade):
        self.grades.append(grade)
    def get_average(self):
        if len(self.grades) == 0:
            return 0
        else:
            return sum(self.grades)/ len(self.grades)
    def display_student_info(self):
        print(f"Student Name: {self.name} | Grades: {self.grades} | Average: {round(self.get_average(),2)} ")

s1 = Student("abdurohman")
s1.add_grade(43)
s1.add_grade(80)
s1.add_grade(98)

s1.display_student_info()