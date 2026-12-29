import csv
import random
from pathlib import Path

from faker import Faker

fake = Faker()
Faker.seed(14)
random.seed(14)

def make_case(number):
    return {
        "case_id": f"BK-2026-{number + 1:05d}",
        "client_last": fake.last_name(),
        "client_first": fake.first_name(),
        "matter_type" : random.choice(["criminal", "family", "immigration", "civil"]),
        "status" : random.choice(["open", "closed"])
    }

cases = []
for i in range(5):
    cases.append(make_case(i))

for case in cases:
    matter_type = case["matter_type"]
    folder_name = f"{case['case_id']}_{case['client_first']}_{case['client_last']}"
    folder = Path("data") / "files" / matter_type / folder_name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "notes.txt").write_text("Fake case notes\n")

with (Path("data") / "cases.csv").open("w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=cases[0].keys())
    writer.writeheader()
    writer.writerows(cases)