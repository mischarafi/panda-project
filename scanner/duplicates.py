#Duplicates --> find where there are two folders that have the same name (one will have _copy but check ignore)
from pathlib import Path

def get_duplicates(folders_df):
    has_id = folders_df["case_id"].notna()

    folders_with_ids = folders_df[has_id]
    sorted_folders = folders_with_ids.sort_values(by='path', ascending=False)
    duplicated = sorted_folders.duplicated(subset=['case_id'], keep='last')
    dup_folders = sorted_folders[duplicated].copy()
    
    dup_folders["defect"] = "duplicate"
    
    dup_folders["new_path"] = [
            Path("quarantine") / row.path.parent.name / row.path.name
        for row in dup_folders.itertuples()
    ]
    
    return dup_folders[["case_id", "path", "defect", "new_path"]]