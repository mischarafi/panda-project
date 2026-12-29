import csv
import random
from pathlib import Path
from faker import Faker
import shutil
from generator.generator_utils import *

random.seed(14)
answers = []  
cases = []
data_path = Path("data")

if data_path.exists() and data_path.is_dir():
    shutil.rmtree(data_path)

(Path("data")).mkdir(parents=True, exist_ok=True)

fake = Faker()
Faker.seed(14)

for i in range(110):
    cases.append(make_case(i, fake))

cases, orphans = cases[:-10], cases[-10:]

for orphan in orphans: 
    answer_key = get_answer_key(orphan.case_id, orphan.matter_type, Defect.ORPHANED)
    answers.append(answer_key)
    folder = folder_name_builder(orphan.case_id, orphan.client_last, orphan.client_first)
    make_folder(orphan.matter_type, folder)

        
for case in cases:
    random_num = random.random()
    matter_type = case.matter_type
    folder_name = folder_name_builder(case.case_id, case.client_last, case.client_first)
    defect = Defect.NONE
    
    if random_num < 0.05: #MISSING
        answer_key = get_answer_key(case.case_id, "", Defect.MISSING)
        answers.append(answer_key)
        continue
    
    if random_num < 0.15 : #TYPO
        last_name = add_typo(case.client_last)
        folder_name = folder_name_builder(case.case_id, last_name, case.client_first)
        defect = Defect.MISNAMED
    elif 0.15 <= random_num < 0.20:  #NO_ID
        folder_name = folder_name_builder(case.client_last, case.client_first)
        defect = Defect.NO_ID
    elif 0.20 <= random_num < 0.23:  #Misplaced
        defect = Defect.MISPLACED
        new_types = [m_type for m_type in matter_types if m_type != matter_type]
        matter_type = random.choice(new_types)
    elif random_num > 0.95:  #DUPLICATE 
        make_folder(matter_type, folder_name)
        folder_name = folder_name + "_copy"
        defect = Defect.DUPLICATE
    
    if defect != Defect.NONE:
        answer_key = get_answer_key(case.case_id, matter_type, defect)
        answers.append(answer_key)
    
    make_folder(matter_type, folder_name)



with (Path("data") / "cases.csv").open("w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=Case.get_keys())
    writer.writeheader()
    writer.writerows([case.as_dict() for case in cases])
    
if len(answers) > 0:
    with (Path("data") / "answer_key.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=answers[0].keys())
        writer.writeheader()
        writer.writerows(answers)