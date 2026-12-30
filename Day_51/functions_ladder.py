def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
print(celsius_to_fahrenheit(38))
def filter_positive(*numbers):
    postive = []
    for number in numbers:       
        if number > 0:
            postive.append(number)
    return postive
print(filter_positive(-3, 9, 3, 0, 34))

def calculate_cart_total(*price, tax_rate=0.15, discount=10):
    subtotal= 0
    for p in price:
        if p <= 0:
            continue
        subtotal += p
    discount_amount = subtotal * (discount / 100)
    tax_amount = round((subtotal - discount_amount) * tax_rate, 2)
    final_total = round(subtotal - discount_amount + tax_amount, 2)
    full_info = {
        "sub_total": subtotal, 
        "discount_amount": discount_amount, 
        "tax_amount": tax_amount,
        "final_total": final_total
    }
    return full_info
print(calculate_cart_total(83, 20, 53, 0, 24, 48))