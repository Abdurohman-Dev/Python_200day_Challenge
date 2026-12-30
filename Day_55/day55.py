## Easy Level
def celsius_to_fahrenheit(c):
    return round((c * 9/5) + 32, 1)
print(celsius_to_fahrenheit(38))
## Medium level
def filter_by_length(words, min_length):
    select_words = [word for word in words if len(word) >= min_length]
    return select_words
print(filter_by_length(["word", "eat", "typing", "drink", "write"], 4))
print(filter_by_length([],3))
## Hard level
def summarize_cart(items):
    for key, value in items:
        total_items = [sum(qty) for name, price, qty in value]
        total_cost = [price * qty for name, price, qty in value]
    return {
        "total_items": total_items,
        "total_cost": total_cost
    }
print(summarize_cart([{"name": "book", "price": 150, "qty": 2}]))