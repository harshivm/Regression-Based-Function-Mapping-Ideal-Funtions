import numpy as np

class FunctionSelector:
    """Selects the best-fitting ideal functions for training data."""

    def __init__(self, train_df, ideal_df):
        self.train_df = train_df
        self.ideal_df = ideal_df
        self.best_funcs = {}
        self.max_devs = {}

    def choose_best(self):
        for col in self.train_df.columns[1:]:  # skip X
            y_train = self.train_df[col]
            errors = {}
            for ideal_col in self.ideal_df.columns[1:]:
                y_ideal = self.ideal_df[ideal_col]
                error = np.sum((y_train - y_ideal) ** 2)
                errors[ideal_col] = error
            best_fit = min(errors, key=errors.get)
            self.best_funcs[col] = best_fit
            self.max_devs[col] = np.max(np.abs(y_train - self.ideal_df[best_fit]))
        return self.best_funcs, self.max_devs
