def analyze_prices(*prices):
    if not prices : return None
    else:
        average = round(sum(prices) / len(prices), 2)
    return min(prices), max(prices), average
low, high, avg = analyze_prices(30, 69, 12, 43, 45, 64, 26, 92)
print(f"Low: {low}")
print(f"high: {high}")
print(f"average: {avg}")