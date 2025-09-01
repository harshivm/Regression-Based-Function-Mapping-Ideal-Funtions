import pandas as pd
from exceptions import DataLoadError

class DataLoader:
    """Loads train, ideal, and test CSV files into Pandas DataFrames."""

    def __init__(self, train_file="train.csv", ideal_file="ideal.csv", test_file="test.csv"):
        self.train_file = train_file
        self.ideal_file = ideal_file
        self.test_file = test_file

    def load_all(self):
        try:
            train = pd.read_csv(self.train_file)
            ideal = pd.read_csv(self.ideal_file)
            test = pd.read_csv(self.test_file)
        except Exception as e:
            raise DataLoadError(f"Error loading CSV files: {e}")

        return train, ideal, test
