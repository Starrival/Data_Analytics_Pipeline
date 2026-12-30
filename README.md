# Automated Data Analytics Pipeline

<img width="1217" height="1292" alt="Automated Data Workflow Pipeline" src="https://github.com/user-attachments/assets/16e87641-c3e7-4af7-8805-9d5a1d49fc68" />


A beginner-level Python project that automates the process of importing, cleaning, categorising, analysing, and saving data using Pandas and NumPy.

## About the Project

This project focuses on building a simple automated data analytics pipeline using a student performance dataset.

The pipeline takes an uncleaned dataset as input, processes it through multiple stages, performs basic analysis, and saves the resulting datasets automatically.

I built this project as part of my journey into Data Analytics to understand how different data processing concepts work together in a practical, end-to-end workflow.

## Pipeline Workflow

The project consists of five main stages:

### 1. Data Import
- Imports the raw dataset using Pandas.
- Loads the data into a DataFrame for further processing.

### 2. Data Cleaning
- Removes duplicate records.
- Handles inconsistent data formats and unwanted characters.
- Converts columns into appropriate numerical datatypes.
- Identifies and handles missing values.
- Applies basic filtering to maintain data consistency.

### 3. Data Categorisation
- Categorises students based on their examination scores.
- Classifies attendance into different categories: Low, Short, and Nice.
- Uses Pandas' `cut()` function to create categorical columns.

### 4. Data Analysis
- Groups students based on their attendance categories.
- Calculates average study hours and examination scores.
- Counts the number of students in each category.
- Generates a correlation matrix for numerical columns.

### 5. Data Saving
- Saves the cleaned and categorised dataset as `clean_students_records.csv`.
- Saves the analysis results as `students_analysis.csv`.

## Automation

The entire workflow is organised into separate Python functions.

A single `run_pipeline()` function executes the complete process in sequence, eliminating the need to manually perform each operation every time the pipeline runs.

## Technologies Used

- **Python** – Core programming language.
- **Pandas** – Data manipulation, cleaning, categorisation, and analysis.
- **NumPy** – Numerical operations and correlation analysis.

## Dataset Requirements

The pipeline currently works with datasets that follow the same column structure as the original student performance dataset.

The expected columns are:

- `id`
- `name`
- `study_hrs`
- `attend`
- `prev`
- `sleep`
- `exam`

**Note:** The pipeline is designed around this specific dataset structure. Changes in column names or the expected data format may require modifications to the code.

## Learning Outcomes

As a beginner project, the main objective was to understand how individual Python and Pandas concepts can be combined to build a functional data processing workflow.

Some of the concepts explored include:

- Python functions and modular programming
- Pandas DataFrames and data manipulation
- Handling missing and duplicate values
- String operations and regular expressions
- Datatype conversion
- Data categorisation using `pd.cut()`
- GroupBy and aggregation operations
- Correlation analysis
- Reading and writing CSV files
- Building an automated execution pipeline

## Project Status

This is an introductory project built for learning and practical application. It serves as a foundation for exploring more advanced data analytics concepts and developing more flexible, reusable data pipelines.
