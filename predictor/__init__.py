from .data.loader import DataLoader
from .data.preprocessing import DataPreprocessor

class Predictor:
    def __init__(self, file_path):
        self.data_loader = DataLoader(file_path)
        self.data_preprocessor = DataPreprocessor()
    
    def load_and_preprocess_data(self):
        data = self.data_loader.load_data()
        X_train, X_test, y_train, y_test = self.data_loader.split_data(data)
        scaled_X_train = self.data_preprocessor.scale_data(X_train)
        scaled_X_test = self.data_preprocessor.scale_data(X_test)
        return scaled_X_train, scaled_X_test, y_train, y_test