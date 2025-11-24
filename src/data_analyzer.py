
class DataAnalyzer():

    def __init__(self, mem_clean_info_df):
        self.mem_clean_info_df = mem_clean_info_df

    def highest_paid_amount(self):
        max_value = self.mem_clean_info_df['paidAmount'].max()
        max_value_member_info = self.mem_clean_info_df[self.mem_clean_info_df['paidAmount'] == max_value]
        return max_value_member_info
