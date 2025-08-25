import csv
from datetime import datetime
import sys

def create_report(filename: str, month_name: str, verbose: bool = False) -> str:
    month_num = datetime.strptime(month_name.capitalize(), "%B").month
    total = 0
    by_dept = {}
    employees = []
    with open (filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            birthday = datetime.fromisoformat(row["birthday"])
            if birthday.month == month_num:
                total += 1
                dept = row["department"]
                by_dept[dept] = by_dept.get(dept, 0) + 1
                if verbose:
                    employees.append((row["name"], dept))
    lines = []
    lines.append(f"Report for {month_name} is generated")
    lines.append("---Birthdays---")
    lines.append(f"\nTotal: {total}")
    lines.append("\nBy department:")
    for dept, count in by_dept.items():
        lines.append(f"- {dept}: {count}")
    if verbose and employees:
        lines.append("\nEmployees:")
        for name, dept in employees:
            lines.append(f"* {name} ({dept})")
    return "\n".join(lines)

verbose = "-v" in sys.argv
args = [a for a in sys.argv[1:] if a != "-v"]
filename, month = args
print(create_report(filename, month, verbose))