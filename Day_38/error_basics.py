def calculate_concentration(mineral_weight, total_rock_weight):
    try:
        percentage = (float(mineral_weight) / float(total_rock_weight)) * 100
        return f"Concentration: {round(percentage, 2)}%"
    except ZeroDivisionError:
        return "Error: Total rock weight cannot be zero!"
    except ValueError:
        return "Error: Please enter valid numeric weights!"
print(calculate_concentration("25", "500"))
print(calculate_concentration("25", "0"))
print(calculate_concentration("twenty", "500"))