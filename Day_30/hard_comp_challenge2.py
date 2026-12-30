survey_data = [
    {"site": "Erta Ale", "samples": [("Basalt", 48.5), ("Scoria", 50.1)]},
    {"site": "Tendaho", "samples": [("Basalt", 51.2), ("Rhyolite", 72.4), ("Andesite", 58.9)]},
    {"site": "Asaita", "samples": [("Sandstone", 85.0), ("Basalt", 47.8)]}
]
result = [f"{record['site']} - "f"{rock} ({silica}%)" for record in survey_data for rock, silica in record["samples"] if silica >= 50]
print(result)