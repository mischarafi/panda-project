from rapidfuzz import process, fuzz
from pandas import DataFrame


def get_misnamed(cases_df: DataFrame, folders_df: DataFrame):
    merged_by_name = cases_df.merge(
        folders_df,
        on=["client_last", "client_first"],
        how="right",
        suffixes=("_csv", "_folder"),
        indicator=True,
    )

    is_folders_df_only = merged_by_name["_merge"] == "right_only"
    misnamed_folders = merged_by_name[is_folders_df_only].reset_index(drop=True)

    # temp combined first last key columns for both
    # print(misnamed_folders.columns)
    misnamed_folders["name_key"] = (
        misnamed_folders["client_last"] + " " + misnamed_folders["client_first"]
    ).str.strip()

    cases_df_name_key = (
        (cases_df["client_last"].fillna("") + " " + cases_df["client_first"].fillna(""))
        .str.strip()
        .tolist()
    )

    def find_master_match(query_key):
        if not query_key:
            return None
        # Scans the large master list in C++ speed
        match = process.extractOne(
            query_key, cases_df_name_key, scorer=fuzz.token_sort_ratio, score_cutoff=90
        )
        # match[2] is the integer index in master_df
        return match[2] if match else None

    # call find_master_match once per item in folder name key -- if no match
    misnamed_folders["matched_idx"] = misnamed_folders["name_key"].apply(
        find_master_match
    )

    misnamed_folders = misnamed_folders.dropna(subset=["matched_idx"]).copy()
    misnamed_folders["matched_idx"] = misnamed_folders["matched_idx"].astype(int)

    output = cases_df.merge(
        misnamed_folders,
        left_index=True,
        right_on=["matched_idx"],
        suffixes=("_MASTER", "_FOLDER"),
    )

    # fix the path
    output["new_path"] = [
        row.path.parent
        / f"{row.case_id}_{row.client_last_MASTER}_{row.client_first_MASTER}"
        for row in output.itertuples()
    ]

    output["defect"] = "misnamed"
    return output[["case_id", "path", "defect", "new_path"]]