students = [("Abdu", 83), ("Edlawit", 93), ("abrham", 34), ("Abduselam", 64)]
passed = [f"{name} passed with {score}" for name, score in students if score > 50]
print(passed)
# names = [" abdu", "sara", "edlawit", "kebede", "abrham"]
# clean_name = [name.strip().title() for name in names]
# print(clean_name)