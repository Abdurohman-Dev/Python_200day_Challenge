try:
    with open("inventory.txt", "r") as file:
        total_inventory_value = 0
        out_of_stock_items = []
        print("=== All Inventory Items ===")
        for line in file:
            parts = line.split(",")
            item_name = parts[0].strip()
            price = int(parts[1].strip())
            quantity = int(parts[2].strip())
            item_total_value = quantity * price
            print(f"-{item_name} | Price: ${price} | Qty: {quantity} | Total value:{item_total_value}")
            total_inventory_value += price * quantity
            if quantity ==0:
                out_of_stock_items.append(item_name)
        print(f"\nTotal Inventory Value: ${total_inventory_value}")
        print("\n=== Out of Stock items: ===")
        for item in out_of_stock_items:
            print(f"-{item} is out of stock.")
except FileNotFoundError:
    print(f"Sorry, file is not here! please proof your file name.")