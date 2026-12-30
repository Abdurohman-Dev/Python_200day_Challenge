samples = [
    ("Basalt", 45.5),
    ("Gold", 12.0),
    ("Granite", 78.2), 
    ("Silver", 30.0), 
    ("Limestone", 62.8), 
    ("Copper", 50.0)
]
heavy_names = [name.upper() for name, height in samples if height > 50]
status_labels = ["Heavy" if height >= 50 else "Light" for name, height in samples]
print(heavy_names)
print(status_labels)