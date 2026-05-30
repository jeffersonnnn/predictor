import pandas as pd
from sklearn.preprocessing import StandardScaler

class DataPreprocessor:
    def __init__(self):
        pass
    
    def scale_data(self, data):
        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(data)
        return scaled_data
    
    def encode_categorical(self, data):
        # add categorical encoding logic here
        pass