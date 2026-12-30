samples = [("Basalt", 48.5), ("Rhyolite", 72.4), ("Andesite", 58.9), ("Halite", 0.5)]
unpacking = [f"{name}: {silica}%" for name, silica in samples if silica >= 50]
print(unpacking)