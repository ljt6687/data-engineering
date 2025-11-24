from data_cleaner import MemberDataCleaner
import pandas as pd

def main():
    member_info_df = pd.read_csv("../data/input/memberInfo.csv", index_col=False)
    #print(member_info_df)
    member_paid_info_df = pd.read_csv("../data/input/memberPaidInfo.csv", index_col=False)
    #print(member_paid_info_df)

    data_cleaner = MemberDataCleaner(mem_info_df=member_info_df, mem_paid_info_df=member_paid_info_df)
    member_info_merged_df = data_cleaner.keep_only_mem_info()
    print(member_info_merged_df)

    conflicts_removed_df = data_cleaner.remove_conflicting_names(member_info_merged_df)
    print(conflicts_removed_df)

    conflicts_removed_df.to_csv("../data/output/outputFile.csv", index=False)


if __name__ == '__main__':
    main()