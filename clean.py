import pandas as pd
import numpy as np

def cleaner(df):
    df = df.drop_duplicates()
    # removed all the duplicated rows

    columns = ['study_hrs', 'attend', 'prev', 'sleep', 'exam'] # selected all columns with issues
    for c in columns:
        df[c] = df[c].str.replace(r'&#x20;|hrs|h|%|/100', '', regex=True).str.strip()
        df[c] = pd.to_numeric(df[c], errors='coerce')
        df[c] = df[c].replace('', df[c].median(), regex=True)
        df[c] = df[c].fillna(df[c].median())
        # what we did is :
        # 1. remove any spaces, hrs, h, % or / 100 and replce them with "" means nothing, then .str.strip() to remove any extra spaces
        # fill all the empty cells with medians of those particular columns only

    df['prev'] = df['prev'][(df['prev'] >= 0) & (df['prev'] <= 100)] # limit prev values between 0-100
    df['exam'] = df['exam'][(df['exam'] >= 0) & (df['exam'] <= 100)] # limit exam score between 0 -100 since no students can score more than 100 (also assuming no negative marking, so score can't be negaive as well)
    df['prev'] = df['prev'].fillna(df['prev'].median()) # when you do the previous two lines, pandas replaces the impossible values containing cells and replaces them with NaN, this will replace them
    df['exam'] = df['exam'].fillna(df['exam'].median())

    return df


