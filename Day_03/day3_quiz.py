# year = int(input("Enter your born: "))
# if year % 4 == 0 :
#     print(f"Leap Year!")
# else:
#     print(f"Not a Leap Year!")

username = input(f"Enter username: ")
if username == "admin":
    password = input("Enter password: ")
    if password == "python123":
        print(f"Access Granted! Welcome Admin.")
    else:
        print(f"Incorrect password!")
else:
    print(f"Unknown User!")