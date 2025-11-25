"""
data_validator.py
Author: Lorenzo Tantalo
Created: 2025-11-25
Last Updated: 2025-11-25

This module contains functions for validating the initial csv member files.
"""

import pandas as pd
from config import MEMBER_INFO_COLUMNS, MEMBER_PAID_INFO_COLUMNS, MEMBER_INFO_SCHEMA, MEMBER_PAID_INFO_SCHEMA

class DataValidator():
    """
    A class used to validate the initial member info csv files.

    Attributes
    ----------
    
    Methods
    -------
    validate_columns()
        ensures the columns of both initial dataframes match the expected column names
    validate_entry_datatypes()
        ensures every value in each column is of the datatype we're expecting for that column

    """

    def validate_columns(self, member_info_df: pd.DataFrame, member_paid_info_df: pd.DataFrame) -> None:
        """
        Validates the columns of each initial dataframe matches the expected columns for the dataframes
        
        Parameters
        ----------
        member_info_df: pd.DataFrame
            the dataframe of the memberInfo csv file
        member_paid_info_df: pd.DataFrame
            the dataframe of the memberPaidInfo csv file
        ----------

        Returns
        -------
        None
        
        """

        member_info_columns = member_info_df.columns.to_list()
        member_paid_info_columns = member_paid_info_df.columns.to_list()

        if sorted(member_info_columns) != sorted(MEMBER_INFO_COLUMNS):
            raise KeyError(f"member_info_df does not include all necessary columns: {MEMBER_INFO_COLUMNS}")
        
        if sorted(member_paid_info_columns) != sorted(MEMBER_PAID_INFO_COLUMNS):
            raise KeyError(f"member_paid_info_df does not include all necessary columns: {MEMBER_PAID_INFO_COLUMNS}")

    def validate_entry_datatypes(self, member_info_df: pd.DataFrame, member_paid_info_df: pd.DataFrame) -> None:
        """
        Validates the datatypes of each value in every column is what we expect it to be
        
        Parameters
        ----------
        member_info_df: pd.DataFrame
            the dataframe of the memberInfo csv file
        member_paid_info_df: pd.DataFrame
            the dataframe of the memberPaidInfo csv file
        ----------

        Returns
        -------
        None
        
        """

        for col in member_info_df.columns.to_list():
            # Get a dataframe of rows for the entries whose datatype does not match what we expect
            bad_rows = member_info_df[~member_info_df[col].apply(lambda value: isinstance(value, MEMBER_INFO_SCHEMA[col]))]
            if not bad_rows.dropna().empty:
                unique_dtypes = list({type(x) for x in bad_rows[col]})
                raise TypeError(f"Column '{col}' has type: {unique_dtypes}" 
                                + f"\nExpected Type: {MEMBER_INFO_SCHEMA[col]}")
        
        for col in member_paid_info_df.columns.to_list():
            # Get a dataframe of rows for the entries whose datatype does not match what we expect
            bad_rows = member_paid_info_df[~member_paid_info_df[col].apply(lambda value: isinstance(value, MEMBER_PAID_INFO_SCHEMA[col]))]
            if not bad_rows.dropna().empty:
                unique_dtypes = list({type(x) for x in bad_rows[col]})
                raise TypeError(f"Column '{col}' has type: {unique_dtypes}" 
                                + f"\nExpected Type: {MEMBER_PAID_INFO_SCHEMA[col]}")

