"""
config.py
Author: Lorenzo Tantalo
Created: 2025-11-25
Last Updated: 2025-11-25

This file defines global constants and configuration values used in
the data validation step of the pipeline. These settings are imported 
rather than passed around, making them easy to adjust in one location
in case they are changed or to be used by multiple classes.

Variables
---------
MEMBER_INFO_COLUMNS : list[str]
    Expected columns of memberInfo.csv

MEMBER_PAID_INFO_COLUMNS : list[str]
    Expected columns of memberPaidInfo.csv

MEMBER_INFO_SCHEMA : dict[str, type]
    Mapping of column names to their expected datatype in memberInfo.csv

MEMBER_PAID_INFO_SCHEMA : dict[str, type]
    Mapping of column names to their expected datatype in memberPaidInfo.csv
"""

MEMBER_INFO_COLUMNS = ['memberId', 'firstName', 'lastName']
MEMBER_PAID_INFO_COLUMNS = ['memberId', 'fullName', 'paidAmount']

MEMBER_INFO_SCHEMA = {'memberId': int, 'firstName': str, 'lastName': str}
MEMBER_PAID_INFO_SCHEMA = {'memberId': int, 'fullName': str, 'paidAmount': int}