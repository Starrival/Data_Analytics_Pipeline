import numpy as np
import pandas as pd
from clean import  cleaner
from categories import category
from analysis import anaylsis
from save import save

def run():
    df = pd.read_csv('F:\Tech Practice\Project 1 analytical pipeline\student_performance_uncleaned_150.csv') # input whatever your dataset's path is 
    df = cleaner(df)
    df = category(df)
    summary = anaylsis(df)
    df = save(df, summary)

run()

