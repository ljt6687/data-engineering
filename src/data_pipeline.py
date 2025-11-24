from data_cleaner import MemberDataCleaner
from data_analyzer import DataAnalyzer
import pandas as pd
import os
from datetime import datetime

class DataPipeline():
    
    def __init__(self, member_info_filename=None, member_paid_info_filename=None, out_filename=None):
        current_time = datetime.now()
        current_time_str = current_time.strftime('%Y_%m_%d_%H_%M_%S_')
        if member_info_filename == None and member_paid_info_filename == None:
            PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
            member_info_filename = PROJECT_ROOT + "/data/input/memberInfo.csv"
            member_paid_info_filename = PROJECT_ROOT + "/data/input/memberPaidInfo.csv"

        self.member_info_df = pd.read_csv(member_info_filename, index_col=False)
        #print(member_info_df)
        
        self.member_paid_info_df = pd.read_csv(member_paid_info_filename, index_col=False)
        #print(member_paid_info_df)

        if out_filename == None:
            self.out_filename = PROJECT_ROOT + f"/data/output/{current_time_str}cleaned_member_info.csv"
        else:
            if out_filename[-4:] != ".csv":
                self.out_filename = PROJECT_ROOT + f"/data/output/{out_filename}.csv"
            else:
                self.out_filename = PROJECT_ROOT + f"/data/output/{out_filename}"

    def run_data_pipeline(self):
        data_cleaner = MemberDataCleaner(mem_info_df=self.member_info_df, mem_paid_info_df=self.member_paid_info_df)
        member_info_merged_df = data_cleaner.keep_only_mem_info()
        #print(member_info_merged_df)

        conflicts_removed_df = data_cleaner.remove_conflicting_names(member_info_merged_df)
        #print(conflicts_removed_df)

        conflicts_removed_df.to_csv(self.out_filename, index=False)

        data_analyzer = DataAnalyzer(mem_clean_info_df=conflicts_removed_df)
        max_value_member_info = data_analyzer.highest_paid_amount()
        #print(max_value_member_info)
        
        totals = data_analyzer.total_paid_amount()
        total_paid_amount, num_entries = totals['total_paid_amount'], totals['num_entries']
        print(f"Total paidAmount: {total_paid_amount} | Number of entries summed: {num_entries}")