site = [
    ["Basalt", "Gold", "Granite"],
    ["Silver", "Basalt", "Copper"],
    ["Gold", "Limestone", "Gold", "Quartz"]
]
all_upper = [name.upper() for recored in site for name in recored]
print(all_upper)
filtered_minerals = [
    name for recored in site 
    for name in recored 
    if name != "Basalt" and len(name) > 4
]
print(filtered_minerals)
site_gold_counts = [recored.count("Gold") for recored in site]
print(site_gold_counts)