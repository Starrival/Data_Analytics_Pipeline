import numpy as np
import pandas as pd

def category(df):
    df['Grade'] = pd.cut(df['exam'],
                         bins= [0, 39, 59, 79, 100],
                         labels=['D','C','B','A'], # grade them from D to A based on exam score
                         )
    df['att_type'] = pd.cut(df['attend'],
                            bins=[0, 49, 74, 100], # bins is used to categorise : 0-49, 50-74, 75-100
                            labels=["Too Low", "Short", "Good to go"])  # comment based on exam score
    return df