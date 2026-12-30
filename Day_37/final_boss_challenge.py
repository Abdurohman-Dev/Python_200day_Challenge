row_scores = {"Abebe": 88, "Sara": 42, "Yonas": 95, "Hana": 67, "Dawit": 55}
course_info = {"course": "Structural Geology", "semester": "II", "credits": 4}
passd_students = {
    name: score 
    for name, score in row_scores.items()
    if score > 60
}
def publish_results(title, *top_students, **metadata):
    print(f"=== {title.upper()} ===")
    for key, value in metadata.items():
        print(f"{key.title()}: {value}")
    print(f"Passed ({len(top_students)}): {", ".join(top_students)}")

publish_results("Final Exam Report", *passd_students, **course_info)