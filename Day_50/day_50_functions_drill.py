def find_max(*numbers):
    if not numbers:
        return None
    else:
        big = numbers[0]
        for n in numbers:
            if n > big:
                big = n
        return big
print(f"Big number:{find_max(53, 63, 26, 62, 63, 73, 92, 98)}")