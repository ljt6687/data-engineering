from data_cleaner import MemberDataCleaner
from data_analyzer import DataAnalyzer
import pandas as pd

class DataPipeline():
    
    def __init__(self):
        self.member_info_df = pd.read_csv("../data/input/memberInfo.csv", index_col=False)
        #print(member_info_df)
        self.member_paid_info_df = pd.read_csv("../data/input/memberPaidInfo.csv", index_col=False)
        #print(member_paid_info_df)

    def run_data_pipeline(self):
        data_cleaner = MemberDataCleaner(mem_info_df=self.member_info_df, mem_paid_info_df=self.member_paid_info_df)
        member_info_merged_df = data_cleaner.keep_only_mem_info()
        #print(member_info_merged_df)

        conflicts_removed_df = data_cleaner.remove_conflicting_names(member_info_merged_df)
        #print(conflicts_removed_df)

        conflicts_removed_df.to_csv("../data/output/outputFile.csv", index=False)

        data_analyzer = DataAnalyzer(mem_clean_info_df=conflicts_removed_df)
        max_value_member_info = data_analyzer.highest_paid_amount()
        #print(max_value_member_info)
        totals = data_analyzer.total_paid_amount()
        total_paid_amount, num_entries = totals['total_paid_amount'], totals['num_entries']
        print(f"Total paidAmount: {total_paid_amount} | Number of entries summed: {num_entries}")