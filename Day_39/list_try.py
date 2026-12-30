rocks = ["Basalt", "Granite", "Limestone", "sandstone"]
try:
    num = int(input("Enter number 1-3: "))
    print(f"rock type: {rocks[num]}")
except ValueError as e:
    print(f"Error: {e}")
except IndexError as e:
    print(f"Error: {e}")