samples = [("Basalt", 48.5), ("Rhyolite", 72.4), ("Andesite", 58.9), ("Peridotite", 42.0)]
unpacking = [f"{name}:" "Felsic" if silica >= 60 else f"{name}:" "Mafic/Intermediate" for name, silica in samples]
print(unpacking)