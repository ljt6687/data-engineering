import pandas as pd

class MemberDataCleaner():
    def __init__(self, mem_info_df: pd.DataFrame, mem_paid_info_df: pd.DataFrame):
        self.mem_info_df = mem_info_df
        self.mem_paid_info_df = mem_paid_info_df
        self.mem_info_merged_df = None
    
    def keep_only_mem_info(self):
        self.mem_info_merged_df = pd.merge(self.mem_info_df, self.mem_paid_info_df, on="id", how="left")
        return self.mem_info_merged_df
    
    def remove_conflicting_names(self, merged_df):
        merged_df['firstname_y'] = merged_df['firstname_y'].fillna(merged_df['firstname_x'])
        
        self.mem_info_merged_df = merged_df[merged_df['firstname_x'] == merged_df['firstname_y']]
        return self.mem_info_merged_df

