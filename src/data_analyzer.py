"""
data_analyzer.py
Author: Lorenzo Tantalo
Created: 2025-11-24
Last Updated: 2025-11-24

This module contains functions for analyzing the cleaned
member dataframe.
"""

import pandas as pd

class DataAnalyzer():
    """
    A class used to analyze the cleaned member info dataframe.

    Attributes
    ----------
    mem_clean_info_df: pd.DataFrame
        the cleaned member info dataframe
    logfile_name: str
        a formatted string for the name of the logfile
    logfile: TextIOWrapper | None = None
        is used to write to the logfile
    
    Methods
    -------
    highest_paid_amount()
        gets the member information of the member who has the highest paidAmount
    total_paid_amount()
        gets the sum of the paid amounts for all valid member entries

    """

    def __init__(self, mem_clean_info_df, logfile_name):
        """
        Parameters
        ----------
        mem_clean_info_df: pd.DataFrame
            the dataframe of the cleaned member entries
        logfile_name: str
            a formatted string for the name of the logfile
        """

        self.mem_clean_info_df = mem_clean_info_df
        self.logfile_name = logfile_name
        self.logfile = None

    def highest_paid_amount(self) -> pd.DataFrame:
        """
        Finds the member entries with the highest paidAmount.
        
        Parameters
        ----------
        ----------

        Returns
        -------
        pd.DataFrame
            returns a pandas dataframe containing the member entries with the highest paidAmount
        
        """

        max_value = self.mem_clean_info_df['paidAmount'].max()
        max_value_member_info = self.mem_clean_info_df[self.mem_clean_info_df['paidAmount'] == max_value]

        # Log step
        self.logfile = open(self.logfile_name, "a")
        self.logfile.write("Member entrie(s) with the max paidAmount have been retrieved." + "\n")
        self.logfile.close()

        return max_value_member_info
    
    def total_paid_amount(self) -> dict[str, int]:
        """
        Finds the total paid amount among the valid member entries.
        
        Parameters
        ----------
        ----------

        Returns
        -------
        dict[str, int]
            returns a dictionary with the total paid amount and number of entries it was summed over.
        
        """

        total_paid_amount = self.mem_clean_info_df['paidAmount'].sum()
        num_entries = self.mem_clean_info_df['paidAmount'].count()

        # Log step
        self.logfile = open(self.logfile_name, "a")
        self.logfile.write("Total Sum of paidAmount for all valid member entries "
                           "and the number of valid member entries has been found." + "\n")
        self.logfile.close()

        return {'total_paid_amount': total_paid_amount, 'num_entries' : num_entries}
