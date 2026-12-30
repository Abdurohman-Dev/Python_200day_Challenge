try:
    num = int(input("Enter num: "))
    print(f"Result: {100 / num}")
except ValueError:
    print("please enter only a number!")
except ZeroDivisionError as e:
    print(f"Error: {e}")