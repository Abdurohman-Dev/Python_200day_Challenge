# user_name = input(f"Enter username: ")
# feedback = input(f"Enter feedback: ")
# try:
#     with open("user_feedback", "a", encoding="utf-8") as file:
#         file.write(f"{user_name}: {feedback}\n")
# except FileNotFoundError:
#     print(f"Sorry, file is not here! please check your file name.")

with open("students_score.txt", "a") as file:
    file.write("abrham, 74\n")
    file.write("abdella, 78\n")
    file.write("mulu, 43\n")
    file.write("abduselam , 64\n")