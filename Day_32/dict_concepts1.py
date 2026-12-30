minerals = ["Quartz", "Calcite", "Diamond", "Talc", "Corundum"]
hardness = [7, 3, 10, 1, 9]
strong_minerals = {mineral: hard for mineral, hard in zip(minerals, hardness) if hard > 5}
print(strong_minerals)