def analyze_grade(mineral_name, *grades):
    if not grades:
        return f"No sample provided for {mineral_name}"
    else:
        average = sum(grades) / len(grades)
        return f"{mineral_name}: {len(grades)} sample analyzed | Average Grade: {round(average, 2)}"
print(analyze_grade("Gold", 4.5, 6.2, 3.8, 5.1,))
print(analyze_grade("Copper", 1.2, 0.9))
print(analyze_grade("Lithium"))
