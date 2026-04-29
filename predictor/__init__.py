from .data.preprocessing import DataPreprocessor

class Predictor:
    def __init__(self, data_path):
        self.data_preprocessor = DataPreprocessor(data_path)
    
    def run(self):
        data = self.data_preprocessor.load_data()
        X_train, X_test, y_train, y_test = self.data_preprocessor.split_data(data)
        # model training and prediction will be added later