sample = [
    ("Basalt", 15),
    ("Gold", 85),
    ("Granite", 30),
    ("Sivler", 60), 
    ("Copper", 45)
]
high_value = [name for name, score in sample if score > 40]
print(high_value)
sample_map = {name: score for name, score in sample}
print(sample_map)