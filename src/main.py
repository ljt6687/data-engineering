from data_pipeline import DataPipeline
import argparse

def read_input():
    parser = argparse.ArgumentParser()
    parser.add_argument("--Info", type=str, required=False, default=None, help="memberInfo.csv file path")
    parser.add_argument("--PaidInfo", type=str, required=False, default=None, help="memberPaidInfo.csv file path")
    parser.add_argument("--o", type=str, required=False, default=None, help="output filename")

    args = parser.parse_args()

    if (args.Info is None) ^ (args.PaidInfo is None) is True:
        parser.error("You must provide BOTH --Info and --PaidInfo, or neither.")
    return {"info_filepath" : args.Info, "paidInfo_filepath" : args.PaidInfo, "out_filename" : args.o}

def main():
    filepaths = read_input()
    data_pipeline = DataPipeline(filepaths['info_filepath'], filepaths['paidInfo_filepath'], filepaths['out_filename'])
    data_pipeline.run_data_pipeline()


if __name__ == '__main__':
    main()