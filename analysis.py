import numpy as np
import pandas as pd

def anaylsis(df):
    summary = df.groupby(df['att_type']).agg( #grouped them by attendance and then used different aggregate operation on different columns
        study_avg = ('study_hrs', 'mean'),
        avg_att = ('attend', 'mean'),
        students_num = ('id', 'count')
    )
 

    return summary