import pandas as pd

class MemberDataCleaner():
    def __init__(self, mem_info_df: pd.DataFrame, mem_paid_info_df: pd.DataFrame):
        self.mem_info_df = mem_info_df
        self.mem_paid_info_df = mem_paid_info_df
        self.mem_info_merged_df = None
    
    def keep_only_mem_info(self):
        self.mem_info_merged_df = pd.merge(self.mem_info_df, self.mem_paid_info_df, on="memberId", how="left")
        return self.mem_info_merged_df
    
    def remove_conflicting_names(self, merged_df):
        clean_names_df = merged_df.copy()
        clean_names_df['fullName'] = clean_names_df['fullName'].fillna(clean_names_df['firstName'] + " " + clean_names_df['lastName'])
        clean_names_df['firstName'] = clean_names_df['firstName'].fillna(clean_names_df['fullName'].apply(lambda fullName: fullName.split(" ")[0]))
        clean_names_df['lastName'] = clean_names_df['lastName'].fillna(clean_names_df['fullName'].apply(lambda fullName: fullName.split(" ")[1]))
        
        clean_names_df = clean_names_df[(clean_names_df['firstName'] + " " + clean_names_df['lastName']) == clean_names_df['fullName']]
        clean_names_df = clean_names_df.drop(columns=["firstName", "lastName"])
        self.mem_info_merged_df = clean_names_df
        return self.mem_info_merged_df

    # def create_fullname(self, merged_df):
    #     cleaned_df = merged_df.copy()
    #     cleaned_df = cleaned_df.drop('firstname_y', axis=1)
    #     cleaned_df['fullname'] = cleaned_df['firstname_x'] + " " + cleaned_df['lastname']
        
    #     cleaned_df = cleaned_df.drop(columns=["firstname_x", "lastname"])
    #     cleaned_df = cleaned_df[['id', 'fullname'] + ['paid amount']]

    #     return cleaned_df