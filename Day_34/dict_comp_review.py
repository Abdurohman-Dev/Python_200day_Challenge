# # stations = ["Awash", "Adama", "Metehara", "Dire Dawa", "Harar"]
# # elevations = [916, 1712, 947, 1276, 1885]
# # high_elv_citys = {
# #     name.upper(): elv 
# #     for name, elv in zip(stations, elevations) 
# #     if elv > 1000
# #}
# # print(high_elv_citys)
water_wells = {"Well_1": 12.5, "Well_2": 45.0, "Well_3": 8.2, "Well_4": 30.1}
water_yield = {
    code: "High Yield" if size > 20 else "Low Yield" 
    for code, size in water_wells.items()
}
print(water_yield)


# regional_wells = {
#     "Afar": {"W-01": 8.5, "W-02": 25.0},
#     "Oromia": {"W-03": 42.0, "W-04": 15.0}
# }
# change_wells = {
#     reg: {
#         code: "Active" if well > 20 else "Dry" 
#         for code, well in wells.items()
#     }   
#     for reg, wells in regional_wells.items()
#     }
# print(change_wells)