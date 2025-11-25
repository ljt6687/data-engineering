import pandas as pd
from config import MEMBER_INFO_COLUMNS, MEMBER_PAID_INFO_COLUMNS, MEMBER_INFO_SCHEMA, MEMBER_PAID_INFO_SCHEMA

class DataValidator():

    def __init__(self):
        pass

    def validate_columns(self, member_info_df: pd.DataFrame, member_paid_info_df: pd.DataFrame):
        member_info_columns = member_info_df.columns.to_list()
        member_paid_info_columns = member_paid_info_df.columns.to_list()
        if member_info_columns != MEMBER_INFO_COLUMNS:
            raise KeyError(f"member_info_df does not include all necessary columns: {MEMBER_INFO_COLUMNS}")
        if member_paid_info_columns != MEMBER_PAID_INFO_COLUMNS:
            raise KeyError(f"member_paid_info_df does not include all necessary columns: {MEMBER_PAID_INFO_COLUMNS}")

    def validate_entry_datatypes(self, member_info_df: pd.DataFrame, member_paid_info_df: pd.DataFrame):
        for col in member_info_df.columns.to_list():
            bad_rows = member_info_df[~member_info_df[col].apply(lambda value: isinstance(value, MEMBER_INFO_SCHEMA[col]))]
            if not bad_rows.dropna().empty:
                bad_info = [(idx, type(val).__name__) for idx, val in bad_rows[col].items()]
                raise TypeError(f"Column '{col}' has invalid type: {list(dict.fromkeys([t for _, t in bad_info]))}" 
                                + f"\nExpected Type: {MEMBER_INFO_SCHEMA[col]}")
        
        for col in member_paid_info_df.columns.to_list():
            bad_rows = member_paid_info_df[~member_paid_info_df[col].apply(lambda value: isinstance(value, MEMBER_PAID_INFO_SCHEMA[col]))]
            if not bad_rows.dropna().empty:
                bad_info = [(idx, type(val).__name__) for idx, val in bad_rows[col].items()]
                print(bad_info)
                raise TypeError(f"Column '{col}' has invalid type: {list(dict.fromkeys([t for _, t in bad_info]))}" 
                                + f"\nExpected Type: {MEMBER_PAID_INFO_SCHEMA[col]}")

