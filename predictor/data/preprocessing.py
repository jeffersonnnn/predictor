from .loader import load_data
import pandas as pd


def preprocess_data(data: pd.DataFrame) -> pd.DataFrame:
    # Perform data preprocessing steps
    data.dropna(inplace=True)
    data.drop_duplicates(inplace=True)
    return data


def load_and_preprocess_data(file_path: str) -> pd.DataFrame:
    data = load_data(file_path)
    if data is not None:
        return preprocess_data(data)
    else:
        return None