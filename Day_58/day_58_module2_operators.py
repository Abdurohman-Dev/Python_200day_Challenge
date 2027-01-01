num = int(input("Enter a number: "))
is_even = num % 2 ==0 
div_3_and_5 = num % 3 == 0 and num % 5 == 0
in_range = 10 <= num <= 50
print(f"Is Even: {is_even} | Div_3_and_5: {div_3_and_5} | In range(10,50): {in_range}")