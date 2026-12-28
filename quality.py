import csv
from pathlib import Path

def get_rate(errors, patients):
    return errors / patients * 100

def get_status(rate):
    if rate > 5:
        return "Above target"
    return "Within target"

file = Path.home() / "ai-learning" / "errors.csv"
report = Path.home() / "ai-learning" / "report.txt"

with open(file) as f, open(report, "w") as out:
    for row in csv.DictReader(f):
        rate = get_rate(int(row["errors"]), int(row["patients"]))
        line = f"{row['department']}: {rate:.1f}% {get_status(rate)}"
        print(line)
        out.write(line + "\n")
