from bokeh.plotting import figure, show, output_file
from bokeh.layouts import gridplot
import pandas as pd

class Visualizer:
    """Handles visualization of training, ideal, and test datasets."""

    @staticmethod
    def plot_all(train_df, ideal_df, test_results):
        output_file("regression_analysis.html")

        p1 = figure(title="Training Data vs Ideal Functions", x_axis_label="X", y_axis_label="Y")
        for col in train_df.columns[1:]:
            p1.line(train_df["x"], train_df[col], legend_label=f"Train {col}", line_width=2)
            if col in test_results["ideal_func"].values:
                ideal_col = test_results[test_results["ideal_func"] == col]
                p1.circle(ideal_col["x"], ideal_col["y"], size=5, color="red", legend_label=f"Ideal {col}")

        p2 = figure(title="Test Data Mapping", x_axis_label="X", y_axis_label="Y")
        p2.circle(test_results["x"], test_results["y"], size=5, color="green", legend_label="Test Points")

        grid = gridplot([[p1, p2]])
        show(grid)
