def summarize_sales(transactions, tax_rate=0.15):
    unique_name = list({name for name, qty, price in transactions})
    item_totals = {
        item: sum([
            qty * price 
            for name, qty, price 
            in transactions if name == item
        ])
        for item in unique_name
    }
    totals = 0
    for key, value in item_totals.items():
        totals += value
    after_tax = totals + (totals * tax_rate)

    return item_totals, after_tax
sales = [
    ("Cement", 10, 850), 
    ("Steel", -2, 1200),
    ("Sand", 5, 400),
    ("Paint", 3, 0), 
    ("Cement", 4, 850), 
]
clear_salse = []
for name, qty, price in sales:
    if qty <= 0 or price <= 0:
        continue
    else:
        clear_salse.append((name,int(qty),float(price)))
totals , after_tax = summarize_sales(clear_salse, 0.35)
print(f"Total: {totals}")
print(f"Grand Total with tax: {after_tax}")