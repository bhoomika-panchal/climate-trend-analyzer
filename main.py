from src.data_generator import generate_data
from src.data_loader import load_data
from src.preprocessing import clean_data
from src.analysis import add_features
from src.forecasting import forecast
from src.insights import generate_insights
from src.visualization import plot_all

def main():
    # 1. Generate dataset (only needed once, but safe to run)
    generate_data()

    # 2. Load data
    df = load_data()

    # 3. Clean data
    df = clean_data(df)

    # 4. Add features (trend + anomaly)
    df = add_features(df)

    # 5. Forecast (returns forecast + confidence interval)
    forecast_values, conf_int = forecast(df)

    # 6. Generate insights
    insights = generate_insights(df)
    print("Insights:", insights)

if __name__ == "__main__":
    main()