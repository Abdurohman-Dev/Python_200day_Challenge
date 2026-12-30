import csv

try:
    with open("employees.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        
        print("=" * 50)
        print(f"{'ID':<5} | {'Name':<15} | {'Department':<12} | {'Salary':<10}")
        print("=" * 50)
        
        # Header (የመጀመሪያውን መስመር) ለማለፍ
        next(reader) 
        
        for row in reader:
            emp_id, name, dept, salary = row
            # :<15 ማለት ለስሙ 15 ቦታ ሰጥቶ በስተቀኝ አስተካክሎ ይደርድረዋል
            print(f"{emp_id:<5} | {name:<15} | {dept:<12} | {salary:<10}")
            
        print("=" * 50)

except FileNotFoundError:
    print("ፋይሉ አልተገኘም!")