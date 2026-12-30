raw_recored = [
    ("Basalt", 36.0),
    ("Gold", 43.5),
    ("Basalt", 57.0),
    ("Silver", 33.0),
    ("Gold", 24.5),
    ("Granite", 76.0),
    ("Silver", 42.5)
]
unique_minerals = list({name for name, weight in raw_recored})
print(unique_minerals)
total_weights = {
    item: sum([weight for name, weight in raw_recored 
    if name == item]) 
    for item in unique_minerals
}
print(total_weights)
bulk_minerals = {
    name.upper(): scores
    for name, scores in total_weights.items() 
    if scores >= 50
}
print(bulk_minerals)
average_weights = {
    item: round(
        sum([scores for name, scores in raw_recored if name == item]) / 
        len([scores for name, scores in raw_recored if name == item]), 2
    )
    for item in unique_minerals
}
print(average_weights)
summary_tags = [
    f"{name}: {weight}kg ({"High" if weight >= 70 else "Normal"})" 
    for name, weight in total_weights.items()
]
print(summary_tags)