def build_expedition_log(leader,*members,**details):
    print(f"=== EXPEDITION LOG ===")
    print(f"Leader: {leader.upper()}")
    if members:
        print(f"Team ({len(members)}): {", ".join(members)}")
    else:
        print(f"Team ({len(members)}): Solo Expedition")
    if details:
        print(f"--- Details ---")
        for name, item in details.items():
            print(f"{name.title()}: {item}")
build_expedition_log(
    "Dr. Dawit", 
    "Sara", "Yonas", "Hana", 
    destination="Danakil depression", 
    days=5, 
    status="Approved"
    )
print("\n" + "="*25 + "\n")
build_expedition_log("Bereket")