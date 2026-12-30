try:
    with open("data.txt", "r") as file:
        total_score = 0
        count = 0
        print("=== 80 እና ከዚያ በላይ ያመጡ ቋንቋዎች ===")
        for line in file:
            parts = line.split(":")
            language = parts[0].strip()
            score = int(parts[1].strip())
            total_score += score
            count += 1
            if score >= 80:
                print(f"- {language}: {score}")
        if count > 0:
            avarage = total_score / count
            print(f"\nየቋንቋወቹ አማካኝ (Avarage) result:-{avarage}")
except FileNotFoundError:
    print(f"Sorry, file is not here! please proof your file name.")