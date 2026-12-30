raw_items = ["Laptop", "Phone", "OUT_OF_STOCK", "Tablet", "INVALID","Watch","Phone"]
clean_items = set(raw_items)
for item in clean_items:
    if item == "OUT_OF_STOCK":
        continue
    elif item == "INVALID":
        continue
    else:
        print(f"Available Product: {item} ")
balance = 500 
while True:
    item_price = int(input(f"Enter item price: "))
    if item_price <= 0:
        print(f"Invalid price! price must be greater than 0.")
        continue
    if item_price > balance :
        print(f"Insufficient funds! Order cancelled.")
        break
    else:
        balance -= item_price
        print(f"Purchase successful! Remaining balance is: {balance}")
        if  balance == 0:
            print(f"Balance is 0. Checkout finished!")
            break