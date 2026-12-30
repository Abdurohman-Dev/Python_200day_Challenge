# # # foods = ["shiro", "tibs", "enjera", "pasta", "mokorani"]
# # # for food in foods:
# # #     print(f"I love {food}")
# # # for i in range(1,11):
# # #     print(f"2 * {i} = {i *2 }")

# # # practice 2 

# # count = 1 
# # while count <=10:
# #     print(f"{count}")
# #     count = count + 1
# #     if count == 6:
# #         break

# numbers = [10,15,20,25,30,35,40,]
# for n in numbers:
#     if n >= 30:
#             continue
#     print(f"{n}")
    
attempts = 0
while attempts <=10:
    attempts += 1
    print(f"Attempt number: {attempts}")
    if attempts == 3:
        print(f"Target Reached!")
        break