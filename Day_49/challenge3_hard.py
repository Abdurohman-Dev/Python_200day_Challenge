def generate_student_report(student_name, *scores, pass_mark=50, **extra_info):
    valid_scores = [s for s in scores if 0 <= s <= 100]
    average = round(sum(valid_scores) / len(valid_scores), 2) if valid_scores else 0.0
    status = "Passed" if average >= pass_mark else "Failed"
    full_info = {
        "name": student_name, 
        "valid_scores": valid_scores, 
        "average": average, 
        "status": status,
        "info": extra_info
    }
    return full_info
report = generate_student_report(
    "Abdurohman", 85, -11, 92, 120, 45, 87, 98, grade="4th year", school="semera"
)
report2 = generate_student_report(
    "Sara", -5, 150, grade="4th year", school="Addis ababa"
)
print(report2)
print(report)