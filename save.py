import numpy as np
import pandas as pd

def save(df, summary):
    df.to_csv('student_report_cleaned.csv')
    summary.to_csv('student_report_summary.csv') 
    # saving it all to two new csvs