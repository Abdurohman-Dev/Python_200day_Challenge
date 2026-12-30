with open("daily_expense.txt", "w") as file:
    file.write("Transport, 50\n")
    file.write("Lunch, 120\n")
with open("daily_expense.txt", "a") as file:
    file.write("Coffee, 30\n")
    file.write("dinner, 150\n")