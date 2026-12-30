minerals = {
    "Gold": "Au",
    "Silver": "Ag",
    "Iron": "Fe",
    "Copper": "Cu"
}
try:
    name = input("Enter mineral name: ").title()
    print(f" Symbol: {minerals[name]}")
except KeyError:
    print(f"Error: {name} not in minerals!")