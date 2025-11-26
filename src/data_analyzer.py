"""
data_analyzer.py
Author: Lorenzo Tantalo
Created: 2025-11-24
Last Updated: 2025-11-25

This module contains functions for analyzing the cleaned
member dataframe.
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from logging_setup import setup_logging
import logging

class DataAnalyzer():
    """
    A class used to analyze the cleaned member info dataframe.

    Attributes
    ----------
    mem_clean_info_df: pd.DataFrame
        the cleaned member info dataframe
    logfile_name: str
        a formatted string for the name of the logfile
    logger: logging.Logger
        the Logger object used to write to our log file
    
    Methods
    -------
    highest_paid_amount()
        gets the member information of the member who has the highest paidAmount
    total_paid_amount()
        gets the sum of the paid amounts for all valid member entries
    extra_analysis()
        generates extra statistics and visuals to analyze member data

    """

    def __init__(self, mem_clean_info_df: pd.DataFrame, logfile_name: str) -> None:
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
        setup_logging(self.logfile_name)
        self.logger = logging.getLogger(__name__)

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
        self.logger.info("Member entrie(s) with the max paidAmount have been retrieved.")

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
        self.logger.info("Total Sum of paidAmount for all valid member entries "
                           "and the number of valid member entries has been found.")

        return {'total_paid_amount': total_paid_amount, 'num_entries' : num_entries}
    
    def extra_analysis(self) -> None:
        """
        Performs extra data analysis on the paid amounts.
        
        Parameters
        ----------
        ----------

        Returns
        -------
        None
        
        """
        analysis_df = self.mem_clean_info_df.copy()
        analysis_df = analysis_df.sort_values(by='paidAmount', ascending=True)
        x = analysis_df['fullName']
        y = analysis_df['paidAmount']

        plt.bar(x, y)
        plt.title("Valid Member Entries vs Paid Amount")
        plt.xlabel("Full Name")
        plt.xticks(rotation=45, ha="right")
        plt.ylabel("Paid Amount")

        plt.tight_layout()
        plt.show()

        metrics = self.mem_clean_info_df['paidAmount'].describe()
        print()
        print(metrics)
        
        upper_limit = (1.5 * (metrics['75%'] - metrics['25%'])) + metrics['75%'] # 1.5 * IQR Rule
        print(f"Q3 + (1.5 * IQR) = {upper_limit}")

        
