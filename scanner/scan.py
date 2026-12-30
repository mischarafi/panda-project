from pathlib import Path
import pandas as pd

data_dir = Path("data/files").iterdir()

folder_cases = []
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

        folder_cases.append(
            {
                "matter_type" : matter_type.name,
                "case_id" : case_id, 
                "client_last" : sliced_case[last_index], 
                "client_first" : sliced_case[first_index],
                "path" : case
            }
        )

folders_df = pd.DataFrame(folder_cases)

cases_csv = Path("data/cases.csv")
cases_df = pd.read_csv(cases_csv)

merged = cases_df.merge(folders_df, on="case_id", how="outer",
                        suffixes=("_csv", "_folder"), indicator=True)

is_folder_only = merged["_merge"] == "right_only"
has_no_id = merged["case_id"].isna()

no_id = merged[is_folder_only & has_no_id]
no_id = no_id[["client_last_folder", "client_first_folder", "matter_type_folder", "path"]]

# we know which rows have no id and we want to know which rows have no folder (so we can compare just those lines)
is_csv_only = merged["_merge"] == "left_only"
no_folder = merged[is_csv_only]

no_folder = no_folder[["case_id", "client_last_csv", "client_first_csv", "matter_type_csv"]]


missing_id = no_folder.merge(no_id, left_on=["client_last_csv", "client_first_csv", "matter_type_csv"],
                            right_on=["client_last_folder", "client_first_folder", "matter_type_folder"],
                             how="outer",
                        suffixes=("_csv", "_folder"), 
                        indicator=True)

is_both = missing_id["_merge"] == "both"

is_left_only = missing_id["_merge"] == "left_only"

left_only = missing_id[is_left_only]

both = missing_id[is_both]

print(both)

df_answers = pd.read_csv("data/answer_key.csv")

merged_answers = both.merge(df_answers, on="case_id", how="left")

print(merged_answers[["case_id","defect"]])
