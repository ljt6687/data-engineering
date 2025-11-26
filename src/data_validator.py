"""
data_validator.py
Author: Lorenzo Tantalo
Created: 2025-11-25
Last Updated: 2025-11-25

This module contains functions for validating the initial csv member files.
"""

import pandas as pd
from logging_setup import setup_logging
import logging
from config import MEMBER_INFO_COLUMNS, MEMBER_PAID_INFO_COLUMNS, MEMBER_INFO_SCHEMA, MEMBER_PAID_INFO_SCHEMA

class DataValidator():
    """
    A class used to validate the initial member info csv files.

    Attributes
    ----------
    logfile_name: str
        a formatted string for the name of the logfile
    logger: logging.Logger
        the Logger object used to write to our log file
    
    Methods
    -------
    validate_columns()
        ensures the columns of both initial dataframes match the expected column names
    validate_entry_datatypes()
        ensures every value in each column is of the datatype we're expecting for that column

    """

    def __init__(self, logfile_name: str) -> None:
        """
        Parameters
        ----------
        logfile_name: str
            a formatted string for the name of the logfile
        """

        self.logfile_name = logfile_name
        setup_logging(self.logfile_name)
        self.logger = logging.getLogger(__name__)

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

        # Check actual vs expected columns
        if sorted(member_info_columns) != sorted(MEMBER_INFO_COLUMNS):
            self.logger.error(f"Expected Columns: {sorted(MEMBER_INFO_COLUMNS)}  |  "
                              "member_info_df Columns: {sorted(member_info_columns)}")
            raise
        
        if sorted(member_paid_info_columns) != sorted(MEMBER_PAID_INFO_COLUMNS):
             self.logger.error(f"Expected Columns: {sorted(MEMBER_PAID_INFO_COLUMNS)}  |  "
                               "member_paid_info_df Columns: {sorted(member_paid_info_columns)}")
             raise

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
                unique_dtypes = list({type(x) for x in bad_rows[col]}) # List of unique datatypes in col
                self.logger.error(f"Column '{col}' in member_info_df has type: {unique_dtypes}  |  "
                                  f"Expected Type: {MEMBER_INFO_SCHEMA[col]}")
                raise
        
        for col in member_paid_info_df.columns.to_list():
            # Get a dataframe of rows for the entries whose datatype does not match what we expect
            bad_rows = member_paid_info_df[~member_paid_info_df[col].apply(lambda value: isinstance(value, MEMBER_PAID_INFO_SCHEMA[col]))]
            if not bad_rows.dropna().empty:
                unique_dtypes = list({type(x) for x in bad_rows[col]}) # Set of unique datatypes in col
                self.logger.error(f"Column '{col}' in member_paid_info_df has type: {unique_dtypes}  |  "
                                  f"Expected Type: {MEMBER_PAID_INFO_SCHEMA[col]}")
                raise

