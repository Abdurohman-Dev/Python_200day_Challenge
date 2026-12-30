mineral_grade = {
    "Gold": [4.5, 6.0, 5.2],
    "Silver": [],
    "Copper": [1.2, "invalid", 0.8]
}
def get_average_grade(data_dict, mineral_name):
    try:
        grades = data_dict[mineral_name]
        if not grades:
            raise ValueError("No grade sample rocorded!")
        avg = sum(grades) / len(grades)
    except KeyError:
        print(f"[{mineral_name}] Error: Mineral not found in database!")
    except ValueError as e:
        print(f"[{mineral_name}] Error: {e}")
    except TypeError:
        print(f"[{mineral_name}] Error: Corrupted non-numeric data found!")
    else:
        print(f"[{mineral_name}] Average grade: {round(avg,2)} g/t")
    finally:
        print("--- Query Complete ---\n")
get_average_grade(mineral_grade, "Gold")
get_average_grade(mineral_grade, "Silver")
get_average_grade(mineral_grade, "Copper")
get_average_grade(mineral_grade, "Platinum")