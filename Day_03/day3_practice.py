# score = int(input(f"Enter your score (0-100): "))
# if score > 100 or score < 0:
#     print(f"Invalid score! please enter between 0 and 100.")
# elif score >= 90:
#     print(f"Grade: A")
# elif score >= 80: 
#     print(f"Grade: B")
# elif score >= 70 :
#     print(f"Grade: C")
# else:
#     print(f"Grade: F (Needs Improvement)")

ticket = input(f"Do you have a ticket? (yes/no): ")
if ticket == "yes":
    age = int(input(f"Enter your age: "))
    if age >= 18: 
        print(f"Welcome! You can enter.")
    elif age < 18 :
        print(f"Sorry, you must be 18 or older.")
else:
    print(f"Please buy a ticket first!")