# # # # # # # def add_numbers(*args):
# # # # # # #     total = 0
# # # # # # #     for number in args:
# # # # # # #         total += number
# # # # # # #     print(total)
# # # # # # # add_numbers(20, 30, 40, 50)
# # # # # # def calculate_total_weight(*weight):
# # # # # #     print(f"samples{weight}")
# # # # # #     return sum(weight)
# # # # # # print(calculate_total_weight(53, 52, 62, 67, 12, 63))
# # # # # # print(calculate_total_weight(35, 62, 23))
# # # # # def log_samples(site_name, *args):
# # # # #     print(f"site: {site_name} | sample quantity: {len(args)}")
# # # # #     for a in args:
# # # # #         print(f"-{a}")
# # # # # log_samples("Erta Ale", "Bsalt", "Scoria", "Obsidian")
# def choose_biggest(*args):
#     big = args[0]
#     for a in args:
#         if a > big:
#             big = a
#     return big
# nums = [3, 78, 6, 64, 25]
# print(choose_biggest(*nums))
# def show_info(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
# info = {"name": "Abebe", "city": "Addis Ababa", "salary": 16000}
# show_info(info)
# def greet_all(greeting, *names):
#         for name in names:
#             print(f"{greeting} {name}")
# names = ["Abebe", "Abdu", "Marta", "Mohammed"]
# greet_all("Hello", *names )
# def describe(title, *args, **kwargs):
#     print(f"title: {title}")
#     print(f"numbers: {args}")
#     print(f"addition: {kwargs}")
# describe("Report", 1,2,3, author="abebe", year=2026)

def calculate(operation, *numbers, **options):
    if operation == "add":
        total = 0
        for n in numbers:
            total += n
        if "round_to" in options:
            total = round(total, options["round_to"])
        return total
    elif operation == "multiply":
        total = 1
        for n in numbers:
            total = total * n
        if "round_to" in options:
            total = round(total, options["round_to"])
        return total
    else:
        return "unknown operation"
print(calculate("add", 1.234, 3, 6, 2, round_to = 2))
print(calculate("multiply", 2, 3, 4))
print(calculate("res", 2,3))
print(calculate("add", *[1.234,2,3], round_to = 2))