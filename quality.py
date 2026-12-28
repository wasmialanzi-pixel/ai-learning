import csv
from pathlib import Path

def get_rate(errors, patients):
    return errors / patients * 100

def get_status(rate):
    if rate > 5:
        return "Above target"
    return "Within target"

file = Path.home() / "ai-learning" / "errors.csv"

with open(file) as f:
    for row in csv.DictReader(f):
        rate = get_rate(int(row["errors"]), int(row["patients"]))
        print(f"{row['department']}: {rate:.1f}% {get_status(rate)}")