# # guests = ["Abebe", "Kebede", "Abebe", "Chala", "Kebede"]
# # change_guests = set(guests)
# # print(f"{change_guests}")

# grades = [85,92,78,64,95]
# grades.remove(92)
# grades.append(88)
# total = len(grades)
# print(f"{grades}")
# print(f"{total}")

raw_data = [10,20,20,30,40,40,50,"Addis", "Hawasa", "Addis"]
clean_set = set(raw_data)
clean_set.add(60)
final_list = list(clean_set)
final_list.pop(7)
final_list_total = len(final_list)
print(f"{final_list}")
print(f"{final_list_total}")