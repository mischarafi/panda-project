from pathlib import Path
import pandas as pd

data_dir = Path("data/files").iterdir()

cases = []
for matter_type in data_dir:
    if not matter_type.is_dir(): continue
    
    for case in matter_type.iterdir():
        sliced_case = case.name.split("_")
        case_id, last_index, first_index = None, 0, 1
        if len(sliced_case) > 2:
            if sliced_case[0].startswith("BK-"):
                last_index = 1
                first_index = 2
                case_id = sliced_case[0]

        cases.append(
            {
                "matter_type" : matter_type.name,
                "case_id" : case_id, 
                "client_last" : sliced_case[last_index], 
                "client_first" : sliced_case[first_index],
                "path" : case
            }
        )

folders_df = pd.DataFrame(cases)

cases_csv = Path("data/cases.csv")
cases_df = pd.read_csv(cases_csv)

merged = cases_df.merge(folders_df, on="case_id", how="outer",
                        suffixes=("_csv", "_folder"), indicator=True)

