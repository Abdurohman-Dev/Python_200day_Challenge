try:
    with open("daily_expense.txt", "r") as read_file:
        total_expense = 0
        with open("expense_summary.txt", "w", encoding="utf-8") as write_file:
            write_file.write("=== DAILY EXPENSE SUMMARY ===\n")
            for line in read_file:
                forms = line.split(",")
                item_name = forms[0].strip()
                price = int(forms[1].strip())
                total_expense += price
                write_file.write(f"-{item_name}: {price} ETB\n")
            write_file.write("-------------------------------\n")
            write_file.write(f"Total Expense:{total_expense} ETB")
except FileNotFoundError:
    print(f"Sorry, file is not here! please check your file name.")