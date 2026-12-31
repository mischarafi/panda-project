from pandas import DataFrame

def join_row_elements(old_path: str, matter_type: str):
        path_elements = old_path.split("/")
        if (len(path_elements) > 2):
            path_elements[2] = matter_type
        return "/".join(path_elements)
    
def get_misplaced(df_cases: DataFrame, df_folders: DataFrame):
    # match on id and hten find where type doesn't match take the df cases
    merge_on_case_id = df_cases.merge(df_folders, on="case_id", how="inner", suffixes=("_CSV", "_FOLDER"))
    # find where the matter_type doesn't match 
    print(merge_on_case_id.columns)
    is_misplaced = merge_on_case_id["matter_type_CSV"] != merge_on_case_id["matter_type_FOLDER"]
    misplaced = merge_on_case_id[is_misplaced]
    
    misplaced["new_path"] = [
        join_row_elements(str(row.path), str(row.matter_type_CSV))
        for row in misplaced.itertuples() 
    ]
    misplaced["defect"] = "misplaced"
    return misplaced[["case_id", "path","defect", "new_path"]]
   