---
title: Project Design Choices
author: Lorenzo Tantalo
creation date: 2025-11-25
---

# Project Design Choices

## Overview
This document outlines the key decisions for the project design choices.

## Object-Oriented Structure
The architecture uses an object-oriented structure to adhere to modular design and the Single Repsonsibility design principle.
Each class should only have one general functionality. This enhances scalability, maintainability, testing, and understandability.

### Module Choices
Here we discuss each class with an explanation of why they exist.
- **DataPipeline:**
  - Used to handle initial file setup logic
  - Combines all necessary external classes and functions in sequence to create the data pipeline and output files
- **DataValidator:**
  - Used to validate that the format of the data initially read in is the same as what we expect and need it to be prior to cleaning and analysis
- **DataCleaner:**
  - Contains the logic to merge the initial dataframes, remove conflicting names, and format the final dataframe
- **DataAnalyzer:**
  - Contains the logic to analyze the final, cleaned dataframe, creating data for the report

### Extra Modules
The following are supporting modules for the overall code.
- **main.py**
  - Handles initial argument inputs at program runtime
  - Acts as the driver to create DataPipeline and simply run it
- **logging_setup.py**
  - Creates the Logger object that is used in every class and step of the data pipeline to output to the log file

## Project Directory Structure
The project directory contains various subdirectories. Each subdirectory serves a distinct respnsibility, similar to the purpose of Object-Oriented Design. This allows for scalability, as it is visually easy to understand the overall project file structure. Without the following subdirectories, the project structure would become confusing and obscure, especially for a new user.
- **data:**
  - Contains an input subdirectory for the input CSV files
  - Contains an output subdirectory for the cleaned CSV file and the auto-generated report
- **logs:**
  - Contains daily log files that capture the status of every program run
- **src:**
  - Contains all python files that create and run the data pipeline

## Conclusion
This Data Pipeline project takes advantage of OOP and modular design to allow for scalability and enhance user understanding of the sequence of events. It also uses utility modules to run and log the program. The project directory is split into various subdirectories, each having a single purpose, also enabling scalability and understandability.

**Next Steps:**
  - Create logic to save more detailed data about the data validation and cleaning steps 
  - Implement Unit Testing
  - Perform Deeper Analysis