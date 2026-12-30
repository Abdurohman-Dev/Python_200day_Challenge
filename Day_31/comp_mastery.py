lab_batches = [
    {"batch_id": "B-101", "samples": [("Basalt", 48.5, True), ("Rhyolite", 72.4, True), ("Scoria", 50.1, False)]},
    {"batch_id": "B-102", "samples": [("Andesite", 58.9, True), ("Halite", 0.5, True), ("Granite", 71.0, False)]},
    {"batch_id": "B-103", "samples": [("Sandstone", 85.0, True), ("Gabbro", 49.2, True)]}
]
valid_samples = [
        f"[{record['batch_id']}] {rock} -> {'HIGH SILICA' if silica > 60 else 'NORMAL SILICA' } ({silica}%)"
        for record in lab_batches 
        for rock, silica, is_valid in record['samples']
        if is_valid
    ]
print(valid_samples)