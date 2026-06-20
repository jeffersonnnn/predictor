import pandas as pd
from .preprocessing import preprocess_data

def load_data(file_path):
    data = pd.read_csv(file_path)
    return preprocess_data(data)
