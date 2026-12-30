## Level 1 Warm-up
def reverse_string(text):
    return text[::-1]
print(reverse_string("Programmer"))

## Level 2 medium
def find_even_numbers(*numbers):
    even_number = []
    for number in numbers:
        if number % 2 == 0:
            even_number.append(number)
    return even_number
print(find_even_numbers(3, 5))
## High Level Mini Project
def analyze_grade(student_name, *grades, passing_grade=50):
    valid_grade = [grade for grade in grades if 100 >= grade >= 0]
    highest = max(valid_grade) if valid_grade else None
    lowest = min(valid_grade) if valid_grade else None
    average = round(sum(valid_grade) / len(valid_grade), 2) if valid_grade else 0.0
    status = "Pass" if passing_grade <= average else "Fail"
    return {
        "name": student_name, 
        "valid_grades": valid_grade, 
        "highest": highest, 
        "lowest": lowest,
        "average": average,
        "status": status
    }

print(analyze_grade("Abdurohman", 35, 0, 80, 29 , 93, 73, 82, -2))
print(analyze_grade("nejat"))