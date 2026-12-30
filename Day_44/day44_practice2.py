def calculate_net_revenue(weight,price_per_kg, tax_rate=0.15):
    if weight <= 0 or price_per_kg <= 0:
        return 0.0
    gross = weight * price_per_kg
    tax = gross * tax_rate
    net_revenue = gross - tax
    return round(net_revenue, 2)
def process_mineral_batch(mineral_list):
    total_net_revenue = 0
    for name, weight, price in mineral_list:
        net_revenue = calculate_net_revenue(weight,price)
        if net_revenue > 0:
            total_net_revenue += net_revenue
    return total_net_revenue
mineral_list = [("Gold", 10.0, 8500), ("Silver", -5.0, 120), ("Basalt", 50.0, 30)]
print(process_mineral_batch(("Gold", 10, 8500), ("Silver", 50, 30)))