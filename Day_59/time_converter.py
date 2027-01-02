second = int(input("Enter a second: "))
hours = second // 3600
hours_rem = second % 3600
minutes = hours_rem // 60
sec = hours_rem % 60
print(f"{second} seconds = {hours} hour, {minutes} minute, and {sec} second")