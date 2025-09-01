import numpy as np
from database import TestResults

class TestMapper:
    """Maps test dataset to chosen ideal functions with deviation check."""

    def __init__(self, session, test_df, ideal_df, chosen_funcs, max_devs):
        self.session = session
        self.test_df = test_df
        self.ideal_df = ideal_df
        self.chosen_funcs = chosen_funcs
        self.max_devs = max_devs

    def map_points(self):
        results = []
        ideal_x = self.ideal_df["x"].values  # all X values from ideal.csv

        for _, row in self.test_df.iterrows():
            x, y = row["x"], row["y"]

            # Find nearest x from ideal_df (fixes float mismatch)
            idx = (np.abs(ideal_x - x)).argmin()
            closest_x = ideal_x[idx]

            for train_col, ideal_col in self.chosen_funcs.items():
                y_ideal = self.ideal_df.loc[self.ideal_df["x"] == closest_x, ideal_col].values[0]
                delta = abs(y - y_ideal)

                if delta <= np.sqrt(2) * self.max_devs[train_col]:
                    result = TestResults(x=x, y=y, delta_y=delta, ideal_func=ideal_col)
                    self.session.add(result)
                    results.append((x, y, delta, ideal_col))

        self.session.commit()
        return results
