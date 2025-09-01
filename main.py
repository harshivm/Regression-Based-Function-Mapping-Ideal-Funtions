import pandas as pd
from database import get_session
from data_loader import DataLoader
from function_selector import FunctionSelector
from test_mapper import TestMapper
from visualizer import Visualizer

def main():
    # DB session
    session = get_session()

    # Load CSV data
    loader = DataLoader()
    train_df, ideal_df, test_df = loader.load_all()

    # Select best ideal functions
    selector = FunctionSelector(train_df, ideal_df)
    best_funcs, max_devs = selector.choose_best()
    print("Best Ideal Functions:", best_funcs)

    # Map test data
    mapper = TestMapper(session, test_df, ideal_df, best_funcs, max_devs)
    
    results = mapper.map_points()

    # Convert results to DataFrame for visualization
    results_df = pd.DataFrame(results, columns=["x", "y", "delta_y", "ideal_func"])

    # Visualize
    Visualizer.plot_all(train_df, ideal_df, results_df)

    print("\n Analysis complete. Results saved to functions.db and visualization in regression_analysis.html")

if __name__ == "__main__":
    main()
