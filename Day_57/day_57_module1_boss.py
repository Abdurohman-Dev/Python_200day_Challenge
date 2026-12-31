item_name = input("Eneter item name: ")
price = float(input("Enter price: "))
qty = int(input("Enter quantity: "))
total = qty * price
is_expensive = total >= 100
print(f"Item: {item_name.strip().title()} {type(item_name)} | Total: {total:.2f} {type(total)} | Expensive: {is_expensive} {type(is_expensive)}")
