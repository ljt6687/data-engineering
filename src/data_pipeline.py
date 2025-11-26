"""
data_pipeline.py
Author: Lorenzo Tantalo
Created: 2025-11-24
Last Updated: 2025-11-24

This module contains file handling for I/O and calls helper functions
from other modules in sequence to create the data pipeline.
"""

from data_validator import DataValidator
from data_cleaner import MemberDataCleaner
from data_analyzer import DataAnalyzer
import pandas as pd
import os
from datetime import datetime

class DataPipeline():
    """
    A class used to create and run the data pipeline for member info.

    Attributes
    ----------
    logfile_name: str
        a formatted string for the name of the logfile
    logfile: TextIOWrapper
        the IO wrapper to write to the logfile
    member_info_filename: str
        the full path to the memberInfo.csv
    member_paid_info_filename: str
        the full path to the memberPaidInfo.csv
    member_info_df: pd.DataFrame
        the dataframe for the memberInfo.csv file
    member_paid_info_df: pd.DataFrame
        the dataframe for the memberPaidInfo.csv file
    out_filename: str
        the full path to the output file
    report_filename: str
        the full path to the auto-generated report file
    
    Methods
    -------
    run_data_pipeline()
        Calls functions from other modules in sequence to create the data pipeline
    """
    
    def __init__(self, member_info_filename=None, member_paid_info_filename=None, out_filename=None):
        """
        Parameters
        ----------
        member_info_filename: str
            the full file path to memberInfo.csv
        member_paid_info_filename: str
            the full file path to memberPaidInfo.csv
        out_filename: str
            the file name for the output file
        """

        PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")) # Full system path to project root
        current_time = datetime.now()
        current_day_str = current_time.strftime('%Y_%m_%d_')
        current_time_str = current_time.strftime('%Y_%m_%d_%H_%M_%S_')
        
        # logfile full path
        self.logfile_name = PROJECT_ROOT + f"/logs/{current_day_str[:-4]}/{current_day_str}member_info_pipeline_runs"
        os.makedirs(os.path.dirname(self.logfile_name), exist_ok=True)
        try:
            self.logfile = open(self.logfile_name, "a")
            self.logfile.write("\n-----BEGIN MEMBER INFO DATA PIPELINE-----" + "\n")
            self.logfile.write(f"Time Began: {current_time_str[:-1]}" + "\n")
            self.logfile.close()
        except:
            raise OSError(f"Error writing to {self.logfile_name}")

        # default csv file paths
        if member_info_filename == None and member_paid_info_filename == None:
            member_info_filename = PROJECT_ROOT + "/data/input/memberInfo.csv"
            member_paid_info_filename = PROJECT_ROOT + "/data/input/memberPaidInfo.csv"

        # create dataframes
        try:
            self.member_info_df = pd.read_csv(member_info_filename, index_col=False)
        except:
            raise OSError(f"Failed to read {member_info_filename} CSV file")

        try:
            self.member_paid_info_df = pd.read_csv(member_paid_info_filename, index_col=False)
        except:
            raise OSError(f"Failed to read {member_paid_info_filename} CSV file")

        # handle input for output and report filename
        if out_filename == None:
            self.out_filename = PROJECT_ROOT + f"/data/output/{current_day_str[:-1]}/{current_time_str}cleaned_member_info.csv"
        else:
            if not out_filename.endswith(".csv"):
                self.out_filename = PROJECT_ROOT + f"/data/output/{current_day_str[:-1]}/{out_filename}.csv"
            else:
                self.out_filename = PROJECT_ROOT + f"/data/output/{current_day_str[:-1]}/{out_filename}"

        self.report_filename = PROJECT_ROOT + f"/data/output/{current_day_str[:-1]}/{current_time_str}auto_report.txt"
        
        os.makedirs(os.path.dirname(self.out_filename), exist_ok=True)
        try:
            self.logfile = open(self.logfile_name, "a")
            self.logfile.write(f"memberInfo.csv filepath: {member_info_filename}" + "\n")
            self.logfile.write(f"memberPaidInfo.csv filepath: {member_paid_info_filename}" + "\n")
            self.logfile.write(f"Output filepath: {self.out_filename}" + "\n")
            self.logfile.close()
        except:
            raise OSError(f"Error writing to {self.logfile_name}")

    def run_data_pipeline(self) -> None:
        """
        Calls functions from data_cleaner and data_analyzer in sequence to run the data pipeline.
        
        Parameters
        ----------
        ----------

        Returns
        -------
        None
        
        """

        data_validator = DataValidator()
        data_validator.validate_columns(member_info_df=self.member_info_df, member_paid_info_df=self.member_paid_info_df)
        data_validator.validate_entry_datatypes(member_info_df=self.member_info_df, member_paid_info_df=self.member_paid_info_df)

        # Merge CSV files and remove conflicting names
        data_cleaner = MemberDataCleaner(mem_info_df=self.member_info_df, mem_paid_info_df=self.member_paid_info_df, logfile_name=self.logfile_name)
        member_info_merged_df = data_cleaner.keep_only_mem_info()
        #print(member_info_merged_df)

        conflicts_removed_df = data_cleaner.remove_conflicting_names(member_info_merged_df)
        #print(conflicts_removed_df)

        conflicts_removed_df.to_csv(self.out_filename, index=False)

        # Log step
        self.logfile = open(self.logfile_name, "a")
        self.logfile.write(f"Cleaned data has been written to file: {self.out_filename}" + "\n")
        self.logfile.close()

        # Obtain the necessary metrics from the cleaned dataframe
        data_analyzer = DataAnalyzer(mem_clean_info_df=conflicts_removed_df, logfile_name=self.logfile_name)
        max_value_member_info = data_analyzer.highest_paid_amount()
        #print(max_value_member_info)
        
        totals = data_analyzer.total_paid_amount()
        total_paid_amount, num_entries = totals['total_paid_amount'], totals['num_entries']
        #print(f"Total paidAmount: {total_paid_amount} | Number of entries summed: {num_entries}")

        self.logfile = open(self.report_filename, "a")
        self.logfile.write("The member information of the member(s) with the max paid amount is displayed here:\n\n")
        max_value_copy = max_value_member_info.copy()
        max_value_copy = max_value_copy.reset_index()
        for i in range(len(max_value_copy)):
            self.logfile.write(f"The member's ID is {max_value_copy.loc[i, 'memberId']}.\n")
            self.logfile.write(f"The member's full name is {max_value_copy.loc[i, 'fullName']}.\n")
            self.logfile.write(f"The member's paid amount is {max_value_copy.loc[i, 'paidAmount']}.\n\n")
        self.logfile.write(f"The total paid amount among the {num_entries} valid member entries is {total_paid_amount}.\n")

        # Log step
        self.logfile = open(self.logfile_name, "a")
        self.logfile.write("-----END MEMBER INFO DATA PIPELINE-----" + "\n")
        self.logfile.close()