---
title: Data-Engineering
description: A Data Pipeline to ingest, process, and prepare data for analysis
author: Lorenzo Tantalo
Creation Date: 2025-11-24
Revision Date: 2025-11-26
---

# Overview
This GitHub repository holds the code for a modular data pipeline that ingests, processes, and prepares data for analysis. 

## How to Run Locally
1. Clone the Repository
    1. Click "Code" on the front page of the repository
    2. Copy the URL
    3. In a terminal, navigate to the folder where you want to clone the project
    4. Enter this line: git clone https://github.com/ljt6687/data-engineering.git
    5. Enter this line: cd data-engineering
2. Install all dependencies
    1. Enter this line: pip install -r requirements.txt
3. Run main.py
    1. Enter this line: cd src
    2. Enter this line: python main.py
4. Finding the results
    1. The cleaned CSV file and auto-generated report will be in data -> output -> *todays_date* and are named: "*todays_datetime*_cleaned_member_info.csv" and "*todays_datetime*_auto_report.txt". They are the bottom two files in the directory.
    2. The design document is a markdown file that is named "project_design.md" in the project root.
    3. There is also a file named "report.txt" in the project root that was manually generated with extra information based upon the default data. There is a file named "cleaned_member_info.csv" in the project root to quickly see the expected flat output file.
5. Extra Features
    1. You can optionally enter file paths to two input csv files of the same format using --Info "*memberInfo file path*" and --PaidInfo "*memberPaidInfo.csv file path*"
    2. You can optionally specify an output file name using --o "*output file name*[.csv]"
    3. There is a "logs" subdirectory where you can see every program run and the series of steps it completed.
    4. There is a chart named "paidAmount_bar_chart.png" to support the manually made report based upon the default data.
