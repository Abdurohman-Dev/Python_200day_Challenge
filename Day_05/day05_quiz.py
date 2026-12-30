# users = ["Alice", "Bob", "ADMIN", "Charlie", "SUPERUSER", "David"]
# for user in users:
#     if user == "ADMIN":
#         continue
#     elif user == "SUPERUSER":
#         continue
#     else:
#         print(f"Welcome, {user}")

secret_pin = 1234
attempts = 0
while attempts < 3:
    attempts += 1
    user_pin = int(input(f"Enter PIN: "))
    if user_pin == secret_pin:
        print(f"Attempt {attempts}: Checking PIN...")
        print(f"Correct PIN: Access Granted.")
        break
    else: 
        print(f"Incorrect PIN. Attempts left: {3 - attempts}")
