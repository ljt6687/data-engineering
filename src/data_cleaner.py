"""
data_cleaner.py
Author: Lorenzo Tantalo
Created: 2025-11-24
Last Updated: 2025-11-25

This module contains functions for cleaning the initial csv member files.
"""

import pandas as pd
from logging_setup import setup_logging
import logging

class MemberDataCleaner():
    """
    A class used to clean the initial member info csv files.

    Attributes
    ----------
    mem_info_df: pd.DataFrame
        the dataframe for the memberInfo.csv file
    mem_paid_info_df: pd.DataFrame
        the dataframe for the memberPaidInfo.csv file
    mem_info_merged_df: pd.DataFrame | None = None
        the dataframe of the merged memberInfo and memberPaidInfo csv files
    logfile_name: str
        a formatted string for the name of the logfile
    logger: logging.Logger
        the Logger object used to write to our log file
    
    Methods
    -------
    keep_only_mem_info()
        gets the member information of the member who has the highest paidAmount
    remove_conflicting_names()
        removes conflicting names in the merged member info dataframe

    """
    
    def __init__(self, mem_info_df: pd.DataFrame, mem_paid_info_df: pd.DataFrame, logfile_name: str) -> None:
        """
        Parameters
        ----------
        mem_info_df: pd.DataFrame
            the dataframe of the memberInfo csv file
        mem_paid_info_df: pd.DataFrame
            the dataframe of the memberPaidInfo csv file
        logfile_name: str
            a formatted string for the name of the logfile
        """

        self.mem_info_df = mem_info_df
        self.mem_paid_info_df = mem_paid_info_df
        self.mem_info_merged_df = None
        self.logfile_name = logfile_name
        setup_logging(self.logfile_name)
        self.logger = logging.getLogger(__name__)
    
    def keep_only_mem_info(self) -> pd.DataFrame:
        """
        Merges the two initial dataframes to only consider members with an entry in mem_info_df
        
        Parameters
        ----------
        ----------

        Returns
        -------
        pd.DataFrame
            returns a merged pandas dataframes of the two initial dataframes
        
        """

        try:
            self.mem_info_merged_df = pd.merge(self.mem_info_df, self.mem_paid_info_df, on="memberId", how="left")
        except Exception:
            self.logger.exception("Failed to left merge member_info_df with member_paid_info_df on 'memberId'")
            raise

        # Log step
        self.logger.info("member_info DataFrame Left Merged on memberId with the member_paid_info DataFrame.")
        
        return self.mem_info_merged_df
    
    def remove_conflicting_names(self, merged_df: pd.DataFrame) -> pd.DataFrame:
        """
        Removes entries with conflicting names from the merged dataframe.
        
        Parameters
        ----------
        merged_df: pd.DataFrame
            the merged dataframe of the two initial dataframes
        ----------

        Returns
        -------
        pd.DataFrame
            returns a pandas dataframes of the merged dataframe after removing entries with conflicting names
        
        """

        try:
            # Fill NaN values with information in the same row. Missing information is not a conflict.
            clean_names_df = merged_df.copy()
            clean_names_df['fullName'] = clean_names_df['fullName'].fillna(clean_names_df['firstName'] + " " + clean_names_df['lastName'])
            clean_names_df['firstName'] = clean_names_df['firstName'].fillna(clean_names_df['fullName'].apply(lambda fullName: fullName.split(" ")[0]))
            clean_names_df['lastName'] = clean_names_df['lastName'].fillna(clean_names_df['fullName'].apply(lambda fullName: fullName.split(" ")[1]))
            
            # Log step
            self.logger.info("NaN name values have been copied between the ['firstName' and 'lastName'] and 'fullName' columns.")

            # Remove conflicting names and format the dataframe
            clean_names_df = clean_names_df[(clean_names_df['firstName'] + " " + clean_names_df['lastName']) == clean_names_df['fullName']]
            clean_names_df = clean_names_df.drop(columns=["firstName", "lastName"])
            self.mem_info_merged_df = clean_names_df
        except Exception:
            self.logger.exception("Failed to clean name fields in merged member info DataFrame.")
            raise

        # Log step
        self.logger.info("Member entries with conflicting names have been dropped, "
                           "and 'firstName' and 'lastName' columns have been dropped.")

        return self.mem_info_merged_df
