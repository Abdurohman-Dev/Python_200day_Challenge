while True:
    try:
        weight = float(input("Enter sample weight: "))
        if weight <= 0:
            raise ValueError("Weight must be positive!")
        else:
            print(f"Sample Weight: {weight}")
            break
    except ValueError as e:
        print(f"Error: {e}")
        continue
    except ZeroDivisionError as e:
        print(f"Error: {e}")
        continue