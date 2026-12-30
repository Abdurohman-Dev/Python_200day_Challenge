raw_lab_data = [
    "Gold: 85.5",
    "Basalt: invalid",
    "Silver: 42.0",
    "Copper: -15.0",
    "Granite: 64.5",
    "Gold: 14.5",
    "BrokenRecored"
]
clean_records = []
for line in raw_lab_data:
    try:
        parts = line.split(":")
        name = parts[0].strip()
        weight = float(parts[1].strip())
        if weight <= 0: continue
        else:
            clean_records.append((name, weight))
    except ValueError as e:
        print(f"Error: {e}")
        continue
    except IndexError as e:
        print(f"Error: {e}")
        continue
print(clean_records)
valid_minerals = list({name for name, score in clean_records})
print(valid_minerals)
mineral_summary = {
    item: 
    sum([weight for name, weight in clean_records if name == item])
    for item in valid_minerals
}
print(mineral_summary)