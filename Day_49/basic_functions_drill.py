def is_even(number):
    if number % 2 == 0:
        return True
    return False
print(is_even(3))
def greet_user(name,greeting="Selam"):
    return f"{greeting}, {name}!"
print(greet_user("Abdurohamn", "Hello"))
def calculate_area(length, width):
    if length <= 0 or width <=0: 
        return None
    return length * width
print(calculate_area(-3,35))