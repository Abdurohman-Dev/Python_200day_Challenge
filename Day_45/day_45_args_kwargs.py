def create_lab_report(sample_name, *measurements, **metadata):
    print(sample_name)
    if not measurements:
        print(0.0)
    else:
        print(round(sum(measurements) / len(measurements), 2)) 
    for name, value in metadata.items():
        print(f"{name}: {value}")

create_lab_report("Gold", 6, 3, 7, 2, 6, 2, 7, Geologist= "Osman Yasin", chemist = "Abraham zemene" )
create_lab_report("silver", Geologist = "Abduselam")