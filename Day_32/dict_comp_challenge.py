mineral_prices_usd = {
    "Gold": 85.0,
    "Copper": 0.009,
    "Silver": 1.05,
    "Lithium": 0.02,
    "Platinum": 32.5
}
expensive_minerals = {mineral.upper(): price * 125 for mineral, price in mineral_prices_usd.items() if price > 1}
print(expensive_minerals)