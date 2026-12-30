expeditions = [
    {
        "region": "Afar",
        "team": "Alpha",
        "logs": [
            ("Erta Ale", 612, 48.5, "Active"),
            ("Dallol", -125, 0.2, "Active"),
            ("Tendaho", 380, 72.4, "Archived")
        ]
    },
    {
        "region": "Oromia",
        "team": "Beta",
        "logs": [
            ("Fantale", 2007, 68.1, "Active"),
            ("Wonchi", 3450, 64.0, "Active"),
            ("Bishoftu", 1920, 51.0, "Archived")
        ]
    }
]
active_info= [
    f"{record['region']} ({record['team']}) | {location} [{"Highland" if elevation > 1000 else "Lowland"}]: {silica}% " 
    for record in expeditions 
    for location, elevation, silica, status in record['logs'] 
    if status == "Active" and silica > 50
    ]
print(active_info)