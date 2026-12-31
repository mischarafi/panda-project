def get_recovered_id(cases_df, folders_df):
    merged_csv_folder = cases_df.merge(
        folders_df,
        on="case_id",
        how="outer",
        suffixes=("_csv", "_folder"),
        indicator=True,
    )

    is_folder_only = merged_csv_folder["_merge"] == "right_only"
    has_no_id = merged_csv_folder["case_id"].isna()

    folders_without_id = merged_csv_folder[is_folder_only & has_no_id]
    folders_without_id = folders_without_id[
        ["client_last_folder", "client_first_folder", "matter_type_folder", "path"]
    ]

    # we know which rows have no id and we want to know which rows have no folder (so we can compare just those lines)
    is_csv_only = merged_csv_folder["_merge"] == "left_only"
    cases_without_folder = merged_csv_folder[is_csv_only]
    cases_without_folder = cases_without_folder[
        ["case_id", "client_last_csv", "client_first_csv", "matter_type_csv"]
    ]

    name_matches = cases_without_folder.merge(
        folders_without_id,
        left_on=["client_last_csv", "client_first_csv", "matter_type_csv"],
        right_on=["client_last_folder", "client_first_folder", "matter_type_folder"],
        how="outer",
        indicator=True,
    )

    is_recovered = name_matches["_merge"] == "both"
    recovered_ids = name_matches[is_recovered][
        ["case_id", "client_last_csv", "client_first_csv", "matter_type_csv", "path"]
    ]

    recovered_ids["defect"] = "no_id"

    recovered_ids["new_path"] = [
        row.path.parent / f"{row.case_id}_{row.client_last_csv}_{row.client_first_csv}"
        for row in recovered_ids.itertuples()
    ]

    return recovered_ids
