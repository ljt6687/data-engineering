"""
main.py
Author: Lorenzo Tantalo
Created: 2025-11-24
Last Updated: 2025-11-24

This module contains the optional input argument handling that uses argparse,
and creates an instance of DataPipeline to run the data pipeline.
"""

from data_pipeline import DataPipeline
import argparse

def read_input() -> dict[str, str]:
    """
    Reads in possible argparse arguments that are inputted at the same time the program is run.

    Parameters
    ----------
    ----------

    Returns
    -------
    dict
        a dictionary containing the optional command line arguments
    
    """

    parser = argparse.ArgumentParser()
    parser.add_argument("--Info", type=str, required=False, default=None, help="memberInfo.csv file path")
    parser.add_argument("--PaidInfo", type=str, required=False, default=None, help="memberPaidInfo.csv file path")
    parser.add_argument("--o", type=str, required=False, default=None, help="output filename")

    args = parser.parse_args()

    # XOR operation. Returns true if only one returns true.
    if (args.Info is None) ^ (args.PaidInfo is None) is True:
        parser.error("You must provide BOTH --Info and --PaidInfo, or neither.")
    return {"info_filepath" : args.Info, "paidInfo_filepath" : args.PaidInfo, "out_filename" : args.o}


def main() -> None:
    """
    The main function. This calls the argparse function and feeds that output into
    a new DataPipeline instance. The data pipeline is then run.

    Parameters
    ----------
    ----------

    Returns
    -------
    None

    """

    filepaths = read_input()
    data_pipeline = DataPipeline(filepaths['info_filepath'], filepaths['paidInfo_filepath'], filepaths['out_filename'])
    data_pipeline.run_data_pipeline()


if __name__ == '__main__':
    main()