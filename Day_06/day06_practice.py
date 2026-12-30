# def process_scores(scores,pass_mark=50):
#     passed_students = 0
#     for score in scores:
#         if score >= pass_mark:
#             passed_students += 1
#     return passed_students
# student_score = [45,78,88,30,60,52]
# passed = process_scores(student_score)
# print(f"Passed students count: {passed}")

def calculate_fee(amount,is_memeber=False):
    if is_memeber:
        fee = 0
    elif amount >= 1000:
            fee = amount * 0.02
    else:
        fee = 10
    return fee
first = calculate_fee(1500,True)
second = calculate_fee(2000,False)
therid = calculate_fee(500,False)
print(first)
print(second)
print(therid)