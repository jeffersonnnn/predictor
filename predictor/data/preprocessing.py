import pandas as pd
import numpy as np

def handle_missing_values(df):
    # Replace missing values with mean
    df = df.fillna(df.mean())
    return df

def preprocess_data(df):
    df = handle_missing_values(df)
    # Remove any rows with missing values after filling
    df = df.dropna()
    return df