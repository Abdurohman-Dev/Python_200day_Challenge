try:
    with open("sample.txt", "r") as file:
        content = file.read()

    print("=== 1. USING READ() ===")
    print(content)
except FileNotFoundError:
    print(f"Sorry, file is not here! please proof your file name.")
try:
    with open("sample.txt", "r") as file:
        line1 = file.readline()
        line2 = file.readline()
        line3 = file.readline()
        line4 = file.readline()
        line5 = file.readline()

    print("\n=== 2. USING READLINE() ===")
    print(f"First Line: {line1.strip()}")
    print(f"Second Line: {line2.strip()}")
    print(f"Third Line: {line3.strip()}")
    print(f"Fourth Line: {line4.strip()}")
    print(f"Fifth Line: {line5.split()}")
except FileNotFoundError:
    print(f"Sorry, file is not here! please proof your file name.")
try:
    with open("sample.txt", "r") as file:
        lines = file.readlines()

    print("\n=== 3. USING READLINES() ===")
    print(f"{lines}")
except FileNotFoundError:
    print(f"Sorry, file is not here! please proof your file name.")