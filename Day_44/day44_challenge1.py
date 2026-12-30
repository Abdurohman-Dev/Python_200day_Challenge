def audit_samples(samples):
    valid_count = 0
    rejected_names = []
    for name, weight in samples:
        if weight > 0:
            valid_count += 1
        else:
            rejected_names.append(name)
    return valid_count, rejected_names
samples = [
    ("Gold", 15.5), 
    ("Iron", 0.0), 
    ("Copper", 42.0), 
    ("Quartz", -3.2), 
    ('Silver', 8.0)
    
    ]
count, rejected = audit_samples(samples)
print(f"Valid Samples: {count}")
print(f"Rejected Minerals: {rejected}")