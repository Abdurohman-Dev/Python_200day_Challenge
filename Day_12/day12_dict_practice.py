import csv 
fieldnames = ["Product", "Price", "Quantity"]
data_list = [
    {"Product": "Laptop", "Price": 50000, "Quantity": 2},
    {"Product": "Mouse", "Price": 500, "Quantity": 34},
    {"Product": "Keyboard", "Price": 1500 , "Quantity": 15},
    {"Product": "Phone", "Price": 45000, "Quantity": 50}
]
try:
    with open("products.csv", "w" , newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data_list)

    with open("products.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            item_name = row["Product"]
            price = int(row["Price"])
            quantity = int(row["Quantity"])
            total = quantity * price
            print(f"Product Name: {item_name} | Price: {price} | Quantity: {quantity} | Total Price: {total} ETB")
except FileNotFoundError:
    print("ፋይሉ አልተገኘም!")