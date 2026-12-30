# try:
#     score = float(input("Enter your score: "))
#     print(f"registered score: {score}")
# except ValueError:
#     print(f"Error! please Enter only number.")

def check_depth(depth_input):
    try:
        depth = float(depth_input)
        if depth <= 0:
            raise ValueError("depth greater than 0!")
    except ValueError as e:
        print(f"Error: {e}")
    else:
        print(f"register successfully depth: {depth} meter.")
    finally:
        print("--- security up --- ")
check_depth(54)