# Transform
weights_kg = [2, 5, 10, 3, 8]
changed_gram = [w * 1000 for w in weights_kg]
print(changed_gram)

# Filtering
rocks = ["Basalt", "Gold", "Granite", "Silver", "Limestone", "Copper"]
long_rocks = [r for r in rocks if len(r) > 6]
print(long_rocks)