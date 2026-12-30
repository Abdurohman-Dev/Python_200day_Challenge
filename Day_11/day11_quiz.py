try:
    with open("students_score.txt", "w") as file:
        file.write("Abebe, 80\n")
        file.write("kebede, 45\n")
        file.write("Almaz, 90\n")
    
    with open("students_score.txt", "a") as file:
        file.write("abrham, 74\n")
        file.write("abdella, 78\n")
        file.write("mulu, 43\n")
        file.write("abduselam , 64\n")
except FileNotFoundError:
    print(f"Sorry, file is not here! please check your file name.")
try:
        with open("students_score.txt", "r") as read_file:
            with open("passed_students.txt", "w") as file:
                for line in read_file:
                    forms = line.split(",")
                    student_name = forms[0].strip()
                    score = int(forms[1].strip())
                    if score >= 50:
                        file.write(f"Student Name: {student_name} | Score: {score}\n")
except FileNotFoundError:
    print(f"Sorry, file is not here! please check your file name.")