import csv
from collections import Counter

with open("tickets.csv", newline="") as f:
    counts = Counter(row["category"] for row in csv.DictReader(f))

for category, count in counts.most_common():
    note = "  <- recurring, review for automation" if count >= 3 else ""
    print(f"{category}: {count}{note}")
