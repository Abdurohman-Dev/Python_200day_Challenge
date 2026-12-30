def apply_discount(price, discount_percent=10):
    if price <= 0 or discount_percent < 0:
        return None
    return round(price - (price * discount_percent/100), 2)
print(f"With discount: {apply_discount(8323)}")