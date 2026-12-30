rocks = ["basalt", "granite", "shale", "marble", "obsidian"]
capital_letters = [r.upper() for r in rocks if len(r) > 5]
print(capital_letters)