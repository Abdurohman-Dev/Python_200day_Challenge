def calculate_grade(score):
    if score >= 90 :
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
def is_passed(score):
    if score >=50:
        return True
    else:
        return False
def calculate_average(scores_list):
    if len(scores_list) == 0:
        return 0
    else:
        avarage = sum(scores_list) / len(scores_list)
    return avarage
students = []
while True:
    print(f"=== STUDENT MANAGEMENT SYSTEM ===")
    print(f"1. Add Student")
    print(f"2. View All Students")
    print(f"3. Show Class Average")
    print(f"4. Exit")
    choice = input(f"Please Enter The Option (1-4): ")
    if choice == "1":
        name = input(f"Enter student name: ")
        score = int(input(f"Enter student score: "))
        if score < 0 or score > 100 :
            print(f"Please Enter score between 0 and 100.")
            continue
        grade = calculate_grade(score)
        is_pass = is_passed(score)
        student_data = {"name": name , "score": score, "grade": grade, "is_pass": is_pass}
        students.append(student_data)
    elif choice == "2":
        for student in students:
            print(f"Student Name: {student['name']} | Score: {student['score']} | Grade: {student['grade']} | is_passed: {student['is_pass']}.") 
    elif choice == "3":
        scores_list = []
        for student in students:
            scores_list.append(student["score"])
        class_avarage = calculate_average(scores_list)
        print(f"All Students Avarage is {class_avarage}")
    elif choice == "4":
        print(f"Goodbye!")
        break
    else:
        print(f"Please Enter Only 1-4")