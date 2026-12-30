import csv
try:
    with open("employees.csv", "r" , encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)
        total_salary = 0
        count = 0
        for row in reader:
            salary = int(row[3])
            total_salary += salary
            count += 1
            if row[2] == "Geology":
                print(f"Geology Worker: {row[1]} | Salary: {salary} ETB.")
        average_salary = total_salary / count
        print(f"Average Salary: {average_salary} ETB.")
except FileNotFoundError:
    print(f"Sorry, file is not here! please check your file name.")