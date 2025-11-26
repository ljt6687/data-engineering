"""
data_pipeline.py
Author: Lorenzo Tantalo
Created: 2025-11-24
Last Updated: 2025-11-26

This module contains file handling for I/O and calls helper functions
from other modules in sequence to create the data pipeline.
"""

from data_validator import DataValidator
from data_cleaner import DataCleaner
from data_analyzer import DataAnalyzer
import pandas as pd
import os
from datetime import datetime
from logging_setup import setup_logging, log_blank_line
import logging

class DataPipeline():
    """
    A class used to create and run the data pipeline for member info.

    Attributes
    ----------
    logfile_name: str
        a formatted string for the name of the logfile
    logger: logging.Logger
        the Logger object used to write to our log file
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
    
    def __init__(self, member_info_filename=None, member_paid_info_filename=None, out_filename=None) -> None:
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
        
        # Logfile full path
        self.logfile_name = os.path.join(PROJECT_ROOT, "logs", current_day_str[:-4], f"{current_day_str}member_info_pipeline_runs.log")
        os.makedirs(os.path.dirname(self.logfile_name), exist_ok=True)
        setup_logging(self.logfile_name)
        self.logger = logging.getLogger(__name__)
    
        # Log step
        log_blank_line()
        self.logger.info("-----BEGIN MEMBER INFO DATA PIPELINE-----")

        # Default csv file paths
        if member_info_filename == None and member_paid_info_filename == None:
            member_info_filename = os.path.join(PROJECT_ROOT, "data", "input", "memberInfo.csv")
            member_paid_info_filename = os.path.join(PROJECT_ROOT, "data", "input", "memberPaidInfo.csv")

        # Create dataframes
        try:
            self.member_info_df = pd.read_csv(member_info_filename, index_col=False)
        except Exception as e:
            self.logger.exception(f"Failed to read {member_info_filename} CSV file")
            raise

        try:
            self.member_paid_info_df = pd.read_csv(member_paid_info_filename, index_col=False)
        except Exception as e:
            self.logger.exception(f"Failed to read {member_paid_info_filename} CSV file")
            raise

        # Handle input for output and report filename
        if out_filename == None:
            self.out_filename = os.path.join(PROJECT_ROOT, "data", "output", current_day_str[:-1], f"{current_time_str}cleaned_member_info.csv")
        else:
            if not out_filename.endswith(".csv"):
                self.out_filename = os.path.join(PROJECT_ROOT, "data", "output", current_day_str[:-1], f"{out_filename}.csv")
            else:
                self.out_filename = os.path.join(PROJECT_ROOT, "data", "output", current_day_str[:-1], f"{out_filename}")

        self.report_filename = os.path.join(PROJECT_ROOT, "data", "output", current_day_str[:-1], f"{current_time_str}auto_report.txt")
        
        os.makedirs(os.path.dirname(self.out_filename), exist_ok=True)
        
        # Log step
        self.logger.info(f"memberInfo.csv filepath: {member_info_filename}")
        self.logger.info(f"memberPaidInfo.csv filepath: {member_paid_info_filename}")
        self.logger.info(f"Output filepath: {self.out_filename}")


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

        # Validate initial dataframe columns and entry datatypes
        data_validator = DataValidator(logfile_name=self.logfile_name)
        data_validator.validate_columns(member_info_df=self.member_info_df, member_paid_info_df=self.member_paid_info_df)
        data_validator.validate_entry_datatypes(member_info_df=self.member_info_df, member_paid_info_df=self.member_paid_info_df)

        # Merge CSV files and remove conflicting names
        data_cleaner = DataCleaner(mem_info_df=self.member_info_df, mem_paid_info_df=self.member_paid_info_df, logfile_name=self.logfile_name)
        member_info_merged_df = data_cleaner.keep_only_mem_info()
        conflicts_removed_df = data_cleaner.remove_conflicting_names(member_info_merged_df)

        try:
            conflicts_removed_df.to_csv(self.out_filename, index=False)
        except Exception as e:
            self.logger.exception(f"Failed to write conflicts_removed_df to {self.out_filename}")
            raise

        # Log step
        self.logger.info(f"Cleaned data has been written to file: {self.out_filename}")

        # Obtain the necessary metrics from the cleaned dataframe
        data_analyzer = DataAnalyzer(mem_clean_info_df=conflicts_removed_df, logfile_name=self.logfile_name)
        max_value_member_info = data_analyzer.highest_paid_amount()
        
        totals = data_analyzer.total_paid_amount()
        total_paid_amount, num_entries = totals['total_paid_amount'], totals['num_entries']

        # Auto-generate data analysis report
        with open(self.report_filename, "a") as f:
            f.write("The member information of the member(s) with the max paid amount is displayed here:\n\n")
            max_value_copy = max_value_member_info.copy()
            max_value_copy = max_value_copy.reset_index()

            for i in range(len(max_value_copy)):
                f.write(f"The member's ID is {max_value_copy.loc[i, 'memberId']}.\n")
                f.write(f"The member's full name is {max_value_copy.loc[i, 'fullName']}.\n")
                f.write(f"The member's paid amount is {max_value_copy.loc[i, 'paidAmount']}.\n\n")
            f.write(f"The total paid amount among the {num_entries} valid member entries is {total_paid_amount}.\n")

        # Log step
        self.logger.info("-----END MEMBER INFO DATA PIPELINE-----")

        # Optional extra data analysis
        # data_analyzer.extra_analysis()