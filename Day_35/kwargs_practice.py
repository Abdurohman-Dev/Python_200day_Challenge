def create_site_report(site_name, *minerals, **metadata):
    print(f"=== SITE REPORT: {site_name.upper()} ===")
    if minerals:
        for key, value in metadata.items():
            print(f"{key.title()}: {value}")
        return f"Minerals Found: {",".join(minerals)}"
    else:
        return f"Minerals Found: None"
print(create_site_report("Erta Ale", "Sulfur", "Basalt", "Obsidian", region="Afar", elevation=612, status="Active"))