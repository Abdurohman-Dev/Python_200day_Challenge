def count_items(items_list):
    items_name = [name for name, score in items_list]
    unique_items = list(set(items_name))
    totals = {
        item: sum([score for name, score in items_list if name == item])
        for item in unique_items
    }
    return totals
items = [
    ("Pen", 3), 
    ("Book", 2), 
    ('Pen', 5), 
    ("Pencil", 4), 
    ("Book", 1)
]
print(count_items(items))
