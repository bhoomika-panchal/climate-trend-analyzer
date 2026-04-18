import pandas as pd
def clean_data(df):
    # Convert Date column
    df['Date'] = pd.to_datetime(df['Date'])

    # Remove missing values
    df = df.dropna()

    # Sort by date
    df = df.sort_values(by='Date')

    return df