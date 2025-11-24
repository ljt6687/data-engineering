
class DataAnalyzer():

    def __init__(self, mem_clean_info_df, logfile_name):
        self.mem_clean_info_df = mem_clean_info_df
        self.logfile_name = logfile_name
        self.logfile = None

    def highest_paid_amount(self):
        max_value = self.mem_clean_info_df['paidAmount'].max()
        max_value_member_info = self.mem_clean_info_df[self.mem_clean_info_df['paidAmount'] == max_value]

        self.logfile = open(self.logfile_name, "a")
        self.logfile.write("Member entrie(s) with the max paidAmount have been retrieved." + "\n")
        self.logfile.close()

        return max_value_member_info
    
    def total_paid_amount(self):
        total_paid_amount = self.mem_clean_info_df['paidAmount'].sum()
        num_entries = self.mem_clean_info_df['paidAmount'].count()

        self.logfile = open(self.logfile_name, "a")
        self.logfile.write("Total Sum of paidAmount for all valid member entries "
                           "and the number of valid member entries has been found." + "\n")
        self.logfile.close()

        return {'total_paid_amount': total_paid_amount, 'num_entries' : num_entries}
