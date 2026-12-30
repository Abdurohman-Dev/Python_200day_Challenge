import csv
data = [
    ["Name", "Math", "English", "Science"],
    ["Abdurohman", "85", "78", "90"],
    ["Abrham", "89", "66", "56"],
    ["Abduselam", "64", "75", "43"],
    ["Nuruselam", "45", "87", "76"],
    ["Edlawit", "92", "54", "87"],
]
with open("student_scores.csv", "w",newline="",encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(data)
with open("student_scores.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        name = row[0]
        math_score = int(row[1])
        eng_score = int(row[2])
        science_score = int(row[3])
        total = math_score + eng_score + science_score
        average_score = total / (len(row) - 1)
        if average_score >= 70:
            print(f"{name} - Passed (Avarage: {round(average_score), 2}) ")
        elif average_score < 70:
            print(f"{name} - Failed (Avarage: {round(average_score),2})")
        else:
            print(f"Error!")
