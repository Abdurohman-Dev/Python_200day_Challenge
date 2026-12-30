def check_password(password, min_length=8):
    if not password or len(password) < min_length:
        return "Weak"
    has_upper = any(char.isupper() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(s in ("!,@,#,$,%,^,&,*") for s in password)
    strength = "Strong" if has_special and has_digit and has_upper else "Medium"
    result = {
        "length": len(password), 
        "has_digit": has_digit, 
        "has_upper": has_upper, 
        "has_special": has_special, 
        "strength": strength}
    return result
password1 = check_password("Abdurohman")
password2 = check_password("abc")
password3 = check_password("Abdurohman@123")
password4 = check_password("abdu@fd3")
print(password1)
print(password3)
print(password2)
print(password4)