minerals = ["Gold", "Silver", "Copper", "Platinum", "Iron", "Quartz"]
weights = [12.5, 45.0, 80.2, 8.0, 120.0, 50.0]
heavy_samples = {
    mineral: weight
    for mineral, weight in zip(minerals, weights) 
    if weight > 40
}
print(heavy_samples)
grade_map = {
    name: "Bulk" if weights >= 50 else "Fine" 
    for name, weights in zip(minerals,weights)
}
print(grade_map)