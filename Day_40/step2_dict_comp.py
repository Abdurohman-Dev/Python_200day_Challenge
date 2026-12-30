mineral_prices = {
    "Gold": 8500,
    "Silver": 120,
    "Copper": 45,
    "Platinum": 4200,
    "Iron": 15
}
discounted_prices = {
    name: price - (price * 0.10) 
    for name, price in mineral_prices.items()
}
print(discounted_prices)
expensive_minerals = {
    name.upper(): price
    for name, price in mineral_prices.items()
    if price > 100
}
print(expensive_minerals)