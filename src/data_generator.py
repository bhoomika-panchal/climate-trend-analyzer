import pandas as pd
import numpy as np

def generate_data():
    # Generate monthly dates
    dates = pd.date_range(start="2000-01-01", periods=300, freq='ME')

    # Create realistic climate pattern
    trend = np.linspace(0, 2, 300)
    seasonal = 0.5 * np.sin(np.arange(300) * 2 * np.pi / 12)
    noise = np.random.normal(0, 0.2, 300)

    temperature = 20 + trend + seasonal + noise

    df = pd.DataFrame({
        "Date": dates,
        "Temperature": temperature
    })

    # Save dataset
    df.to_csv("data/raw/climate.csv", index=False)

    print("✅ Data generated successfully")

    return df