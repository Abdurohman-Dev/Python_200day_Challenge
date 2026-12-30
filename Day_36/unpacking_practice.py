# def register_sample(rock, silica, region):
#     print(f"{rock} ({silica}% SiO2) - {region}")
# sample_list = ["Basalt", 49.5, "Afar"]
# sample_dict = {"rock": "Rhyolite", "silica": 32, "region": "Afar"}
# register_sample(*sample_list)
# register_sample(**sample_dict)

def calculate_volume(length,width,height):
    return length * width * height
box_dimensions = [10, 5, 4]
tank_demenssions = {"length": 8, "width": 6, "height": 3}
print(f"Box Volume: {calculate_volume(*box_dimensions)}")
print(f"Tank Volume: {calculate_volume(**tank_demenssions)}")