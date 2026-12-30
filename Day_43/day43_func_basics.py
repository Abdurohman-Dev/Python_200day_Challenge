def calculate_average(total, count):
    return round(total / count, 2)
print(calculate_average(175.5, 4))
print(calculate_average(93.0, 2))
def classify_weight(mineral_name, weight):
    if weight >= 70:
        return f"{mineral_name}: {weight}kg (High)"
    return f"{mineral_name}: {weight}kg (Normal)"
mineral1 = classify_weight("Basalt", 93.0)
mineral2 = classify_weight("Gold", 45.5)
print(mineral1)
print(mineral2)