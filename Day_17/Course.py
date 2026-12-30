class Course:
    def __init__(self,course_name, instractor, max_students = 3):
        self.course_name = course_name
        self.instractor = instractor
        self.max_students = max_students
        self.students = []
    def inroll_student(self,student):
        if self.max_students > len(self.students):
            self.students.append(student)
            print(f"Student {student} are successful registed.")
        else:
            print(f"Dear {student} soryy class is full you can come back next register time.")
    def seats(self):
        return self.max_students - len(self.students)
    def drop_student(self,student):
        if student in self.students:
            self.students.remove(student)
            print(f"student: {student} removed at class.")
        else:
            print(f"student: {student} in not in the class!")
    def display_course_info(self):
        print(f"Course Name: {self.course_name} | Instractor: {self.instractor} | Registerd student: {self.students} | Remaining seats: {self.seats()}")

co1=Course("GIS", "bani")
co2= Course("mapping", "temesgen")
co1.inroll_student("abdurohman")
co1.inroll_student("abduselam")
co1.inroll_student("abdella")
co1.inroll_student("kalkidan")
co1.drop_student("abdella")
co1.inroll_student("kalkidan")
co1.drop_student("abrham")
co1.display_course_info()