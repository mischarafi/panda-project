from pathlib import Path
import pandas as pd

from scanner.duplicates import get_duplicates
from scanner.misnamed import get_misnamed
from scanner.misplaced import get_misplaced
from scanner.no_id import *

plans_csv = Path("data", "plans.csv")
data_dir = Path("data/files").iterdir()

folder_cases = []
for matter_type in data_dir:
    if not matter_type.is_dir():
        continue

    for case in matter_type.iterdir():
        sliced_case = case.name.split("_")
        case_id, last_index, first_index = None, 0, 1
        if len(sliced_case) > 2:
            if sliced_case[0].startswith("BK-"):
                last_index = 1
                first_index = 2
                case_id = sliced_case[0]

        folder_cases.append(
            {
                "matter_type": matter_type.name,
                "case_id": case_id,
                "client_last": sliced_case[last_index],
                "client_first": sliced_case[first_index],
                "path": case,
            }
        )

folders_df = pd.DataFrame(folder_cases)

cases_csv = Path("data/cases.csv")
cases_df = pd.read_csv(cases_csv)

recovered_ids = get_recovered_id(cases_df, folders_df)
dup_folders = get_duplicates(folders_df)
misnamed_paths = get_misnamed(cases_df, folders_df)
misplaced = get_misplaced(cases_df, folders_df)
plans = pd.concat([recovered_ids, dup_folders, misnamed_paths, misplaced])

plans.to_csv(path_or_buf=plans_csv, index=False)


#     MISNAMED = "misnamed"
#     MISSING = "missing"
#     MISPLACED = "misplaced"
#     NO_ID = "no_id"
#     ORPHANED = "orphaned"
#     NONE = "none"
