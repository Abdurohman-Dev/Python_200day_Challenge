sales = [
    ("Cement", 10, 850), 
    ("Steel", -2, 1200),
    ("Sand", 5, 400),
    ("Paint", 3, 0), 
    ("Cement", 4, 850), 
]
clear_sales = []
for name, qty, price in sales:
    if qty <= 0 or price <= 0: continue
    else:
        clear_sales.append((name, int(qty), float(price)))
uniqu_name = list({name for name, qty, price in sales if qty > 0 and price > 0})
print(clear_sales)
print(uniqu_name)