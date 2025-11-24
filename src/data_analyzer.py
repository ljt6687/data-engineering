
class DataAnalyzer():

    def __init__(self, mem_clean_info_df):
        self.mem_clean_info_df = mem_clean_info_df

    def highest_paid_amount(self):
        max_value = self.mem_clean_info_df['paidAmount'].max()
        max_value_member_info = self.mem_clean_info_df[self.mem_clean_info_df['paidAmount'] == max_value]
        return max_value_member_info
    
    def total_paid_amount(self):
        total_paid_amount = self.mem_clean_info_df['paidAmount'].sum()
        num_entries = self.mem_clean_info_df['paidAmount'].count()
        return {'total_paid_amount': total_paid_amount, 'num_entries' : num_entries}
