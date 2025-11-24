from data_cleaner import MemberDataCleaner
from data_analyzer import DataAnalyzer
import pandas as pd
import os
from datetime import datetime

class DataPipeline():
    
    def __init__(self, member_info_filename=None, member_paid_info_filename=None, out_filename=None):
        PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        current_time = datetime.now()
        current_day_str = current_time.strftime('%Y_%m_%d_')
        current_time_str = current_time.strftime('%Y_%m_%d_%H_%M_%S_')
        
        self.logfile_name = PROJECT_ROOT + f"/logs/{current_day_str[:-4]}/{current_day_str}member_info_pipeline_runs"
        os.makedirs(os.path.dirname(self.logfile_name), exist_ok=True)
        self.logfile = open(self.logfile_name, "a")
        self.logfile.write("-----BEGIN MEMBER INFO DATA PIPELINE-----" + "\n")
        self.logfile.write(f"Time Began: {current_time_str[:-1]}" + "\n")

        if member_info_filename == None and member_paid_info_filename == None:
            member_info_filename = PROJECT_ROOT + "/data/input/memberInfo.csv"
            member_paid_info_filename = PROJECT_ROOT + "/data/input/memberPaidInfo.csv"


        self.member_info_df = pd.read_csv(member_info_filename, index_col=False)
        #print(member_info_df)
        
        self.member_paid_info_df = pd.read_csv(member_paid_info_filename, index_col=False)
        #print(member_paid_info_df)

        if out_filename == None:
            self.out_filename = PROJECT_ROOT + f"/data/output/{current_day_str[:-1]}/{current_time_str}cleaned_member_info.csv"
        else:
            if out_filename[-4:] != ".csv":
                self.out_filename = PROJECT_ROOT + f"/data/output/{current_day_str[:-1]}/{out_filename}.csv"
            else:
                self.out_filename = PROJECT_ROOT + f"/data/output/{current_day_str[:-1]}/{out_filename}"
        
        os.makedirs(os.path.dirname(self.out_filename), exist_ok=True)
        self.logfile.write(f"memberInfo.csv filepath: {member_info_filename}" + "\n")
        self.logfile.write(f"memberPaidInfo.csv filepath: {member_paid_info_filename}" + "\n")
        self.logfile.write(f"Output filepath: {self.out_filename}" + "\n")
        self.logfile.close()

    def run_data_pipeline(self):
        data_cleaner = MemberDataCleaner(mem_info_df=self.member_info_df, mem_paid_info_df=self.member_paid_info_df, logfile_name=self.logfile_name)
        member_info_merged_df = data_cleaner.keep_only_mem_info()
        #print(member_info_merged_df)

        conflicts_removed_df = data_cleaner.remove_conflicting_names(member_info_merged_df)
        #print(conflicts_removed_df)

        conflicts_removed_df.to_csv(self.out_filename, index=False)

        self.logfile = open(self.logfile_name, "a")
        self.logfile.write(f"Cleaned data has been written to file: {self.out_filename}" + "\n")
        self.logfile.close()

        data_analyzer = DataAnalyzer(mem_clean_info_df=conflicts_removed_df, logfile_name=self.logfile_name)
        max_value_member_info = data_analyzer.highest_paid_amount()
        #print(max_value_member_info)
        
        totals = data_analyzer.total_paid_amount()
        total_paid_amount, num_entries = totals['total_paid_amount'], totals['num_entries']
        print(f"Total paidAmount: {total_paid_amount} | Number of entries summed: {num_entries}")

        self.logfile = open(self.logfile_name, "a")
        self.logfile.write("-----END MEMBER INFO DATA PIPELINE-----" + "\n\n")
        self.logfile.close()