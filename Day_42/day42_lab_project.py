field_logs = [
    "SiteA | Gold | 12.5 | 8500",
    "SiteB | Basalt | 45.0 | 30",
    "SiteA | Silver | invalid | 120",
    "SiteC | Gold | 8.5 | 8500",
    "SiteB | Copper | -10.0 | 45",
    "CorruptedLineWithoutPipes",
    "SiteC | Silver | 30.0 | 120",
    "SiteA | Basalt | 55.0 | 30"
]
clean_data = []
for line in field_logs:
    try:
        parts = line.split("|")
        site = parts[0].strip()
        mineral = parts[1].strip()
        weight = float(parts[2].strip())
        price = float(parts[3].strip())
        if weight <= 0 or price <= 0: 
            continue
        else:
            clean_data.append((site,mineral,weight,price))
    except ValueError as e:
        continue
    except IndexError as e:
        continue
print(f"\nclean_data: {clean_data}\n")
unique_minerals = list({mineral for site, mineral, weight, price in clean_data})
print(f"unique_minerals: {unique_minerals}")
total_values = {
    item: sum([weight * price 
    for site, mineral, weight, price in clean_data 
    if mineral == item ])
    for item in unique_minerals
}
print(f"total_values: {total_values}")
final_report = [
    f"{name.upper()}: {price} ETB" 
    for name, price in total_values.items() 
    if price >= 10000
]
print(f"final_report: {final_report}")
unique_site = list({site for site, mineral, weight, price in clean_data})
site_revenues = {
    item: sum([weight * price 
    for site, mineral, weight, price in clean_data if site == item]) 
    for item in unique_site }
print(f"site_revenues: {site_revenues}")
high_value_logs = [
    f"{site} - {mineral}: {weight * price}" 
    for site, mineral, weight, price in clean_data 
    if weight * price >= 5000
]
print(f"high_value_logs: {high_value_logs}\n")