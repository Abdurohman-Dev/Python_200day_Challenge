import csv
fieldnames = ["Item", "Category", "Price", "Stock"]
data = [
    {"Item": "Laptop", "Category": "Electronics", "Price": 45000, "Stock":5},
    {"Item": "Desk", "Category": "Furniture", "Price": 3500, "Stock":15},
    {"Item": "Phone", "Category": "Electronics", "Price": 34000, "Stock":20},
    {"Item": "Chair", "Category": "Rurniture", "Price": 2400, "Stock":0},
]
with open("inventory.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)
with open("inventory.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    total_price = 0
    electronics_count = 0
    for row in reader:
        category = row["Category"]
        item = row["Item"]
        stock = int(row["Stock"])
        if stock == 0:
            print(f"WARNING: {item} is Out of Stock!")
        if category == "Electronics":
            price = int(row["Price"])
            total_price += price
            electronics_count += 1
    if electronics_count > 0:
            avg_price = total_price / electronics_count
            print(f"Electronics Item Average Price: {avg_price} ETB")