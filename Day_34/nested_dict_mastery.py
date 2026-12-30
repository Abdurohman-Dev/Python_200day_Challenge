mining_sites = {
    "Adola": {"au_01": 4.5, "au_02": 0.8, "au_03": 6.2},
    "Asosa": {"au_04": 1.2, "au_05": 3.8, "au_06": 0.5},
    "Tigray": {"au_07": 5.1, "au_08": 2.9}
}
high_grade = {
    reg: {
        code.upper(): round(grade * 100, 2) 
        for code, grade in samples.items() 
        if grade > 2
    }
    for reg, samples in mining_sites.items()
    }
print(high_grade)