username = input("Enter username: ")
password = input("Enter passwoerd: ")
display_name = username or "Gust"
can_login = username != "" and password == "1234"
print(f"User: {display_name} | Access Granted: {can_login}")