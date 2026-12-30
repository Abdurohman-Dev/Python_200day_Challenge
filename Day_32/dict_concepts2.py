sample_depths = {
    "bh_01": 45,
    "bh_02": 180,
    "bh_03": 95,
    "bh_04": 310
}
clear_samples = {code.upper(): "Deep Well" if depth > 100 else "Shallow Well" for code, depth in sample_depths.items()}
print(clear_samples)  
