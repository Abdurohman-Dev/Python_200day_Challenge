import csv

fieldnames = ["Transaction_ID", "Product", "Category", "Price", "Quantity" ]
data = [
    {"Transaction_ID": "T101", "Product": "Laptop", "Category": "Electronics", "Price": 40000, "Quantity": 12},
    {"Transaction_ID": "T102", "Product": "Chair", "Category": "Furniture", "Price": 3000, "Quantity": 35},
    {"Transaction_ID": "T103", "Product": "Phone", "Category": "Electronics", "Price": 20000, "Quantity": 47},
    {"Transaction_ID": "T104", "Product": "Table", "Category": "Furniture", "Price": 7000, "Quantity": 12},
    {"Transaction_ID": "T105", "Product": "Monitor", "Category": "Electronics", "Price": 10000, "Quantity": 70},
    {"Transaction_ID": "T106", "Product": "Tablet", "Category": "Electronics", "Price": 22000, "Quantity": 17},
    {"Transaction_ID": "T107", "Product": "Headset", "Category": "Electronics", "Price": 1200, "Quantity": 170},
    {"Transaction_ID": "T108", "Product": "Ac", "Category": "Electronics", "Price": 122000, "Quantity": 8},

]

with open("sales.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)

with open("sales.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    total_electronics_revenue = 0
    total_electronics_quantity = 0
    total_furniture_quantity = 0
    overall_renvenue = 0
    furniture_revenue = 0

    most_sold_item =""
    max_quantity = 0

    highest_revenue_item = ""
    max_revenue = 0
    for row in reader:
        item_name = row["Product"]
        category = row["Category"]
        tr_id = row["Transaction_ID"]
        price = int(row["Price"])
        quantity = int(row["Quantity"])

        total_price = price * quantity
        overall_renvenue += total_price

        print(f"Product: {item_name}| Category: {category} | Transaction_Id: {tr_id} | Price: {price} ETB | Total Revenue: {total_price} ETB" )
        if category == "Furniture":
            furniture_revenue += total_price
            total_furniture_quantity += quantity
        if category == "Electronics":
            total_electronics_quantity += quantity
            total_electronics_revenue += total_price
        if quantity > max_quantity:
            max_quantity = quantity
            most_sold_item = item_name
        if total_price > max_revenue:
            max_revenue = total_price
            highest_revenue_item = item_name
    print(f"\n --- SUMMARY REPORT --- ")
    if total_electronics_quantity > 0:
        print(f"Total Quantity of Electronics: {total_electronics_quantity}")
        print(f"Total Electronics Revenue: {total_electronics_revenue} ETB")

    print(f"Total Quantity of Furniture: {total_furniture_quantity}")
    print(f"Total Furniture Revenue: {furniture_revenue} ETB")

    print(f"Most Sold Item: {most_sold_item } ({max_quantity} units)")
    print(f"Highest Revenue Product: {highest_revenue_item} ({max_revenue} ETB)")
    print(f"Overal Renvenue: {overall_renvenue} ETB")