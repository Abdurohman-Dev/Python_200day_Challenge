import csv
data = [
    ["ID", "Name", "Department", "Salary"],
    [1, "Abdurohman", "Geology", 943599],
    [2, "nuru ", "turism", 15433],
    [3, "Sara", "HR", 12000]
]
with open("employees.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(data)