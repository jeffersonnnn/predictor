import pandas as pd
from sklearn.model_selection import train_test_split

class DataPreprocessor:
    def __init__(self, data_path):
        self.data_path = data_path
    
    def load_data(self):
        return pd.read_csv(self.data_path)
    
    def split_data(self, data):
        X = data.drop('target', axis=1)
        y = data['target']
        return train_test_split(X, y, test_size=0.2, random_state=42)