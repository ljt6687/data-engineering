import pandas as pd

class MemberDataCleaner():
    def __init__(self, mem_info_df: pd.DataFrame, mem_paid_info_df: pd.DataFrame, logfile_name):
        self.mem_info_df = mem_info_df
        self.mem_paid_info_df = mem_paid_info_df
        self.mem_info_merged_df = None
        self.logfile = None
        self.logfile_name = logfile_name
    
    def keep_only_mem_info(self):
        self.mem_info_merged_df = pd.merge(self.mem_info_df, self.mem_paid_info_df, on="memberId", how="left")

        self.logfile = open(self.logfile_name, "a")
        self.logfile.write("member_info DataFrame Left Merged on memberId with the member_paid_info DataFrame." + "\n")
        self.logfile.close()
        
        return self.mem_info_merged_df
    
    def remove_conflicting_names(self, merged_df):
        clean_names_df = merged_df.copy()
        clean_names_df['fullName'] = clean_names_df['fullName'].fillna(clean_names_df['firstName'] + " " + clean_names_df['lastName'])
        clean_names_df['firstName'] = clean_names_df['firstName'].fillna(clean_names_df['fullName'].apply(lambda fullName: fullName.split(" ")[0]))
        clean_names_df['lastName'] = clean_names_df['lastName'].fillna(clean_names_df['fullName'].apply(lambda fullName: fullName.split(" ")[1]))
        
        self.logfile = open(self.logfile_name, "a")
        self.logfile.write("NaN name values have been copied between the ['firstName' and 'lastName'] and 'fullName' columns." + "\n")
        self.logfile.close()

        clean_names_df = clean_names_df[(clean_names_df['firstName'] + " " + clean_names_df['lastName']) == clean_names_df['fullName']]
        clean_names_df = clean_names_df.drop(columns=["firstName", "lastName"])
        self.mem_info_merged_df = clean_names_df

        self.logfile = open(self.logfile_name, "a")
        self.logfile.write("Member entries with conflicting names have been dropped, "
                           "and 'firstName' and 'lastName' columns have been dropped." + "\n")
        self.logfile.close()

        return self.mem_info_merged_df
