deliveries = [
    ("Gold", 10), 
    ("Silver", 25),  
    ("Gold", 15),
    ("Copper", 40), 
    ("Silver", 35)
]
unique_items = list({name for name, sore in deliveries})
unique_items = list(set(unique_items))
print(unique_items)
item_totals = {item: sum([score for name, score in deliveries if name == item]) for item in unique_items}
print(item_totals)