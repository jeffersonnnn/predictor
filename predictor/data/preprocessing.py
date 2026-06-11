# noqa: D100

"""
Module for preprocessing data.
"""

import pandas as pd
from sklearn.model_selection import train_test_split

def split_data(data: pd.DataFrame, test_size: float = 0.2, random_state: int = 42) -> tuple:
    """
    Splits data into training and testing sets.

    Args:
        data (pd.DataFrame): Data to be split.
        test_size (float, optional): Proportion of data to be used for testing. Defaults to 0.2.
        random_state (int, optional): Seed for random number generation. Defaults to 42.

    Returns:
        tuple: Training and testing data.
    """
    try:
        X = data.drop('target', axis=1)
        y = data['target']
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)
        return X_train, X_test, y_train, y_test
    except Exception as e:
        print(f"Error splitting data: {e}")
        return None