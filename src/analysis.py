def add_trend(df):
    # Rolling average (trend)
    df['Rolling_Avg'] = df['Temperature'].rolling(window=12).mean()
    return df


def detect_anomalies(df):
    mean = df['Temperature'].mean()
    std = df['Temperature'].std()

    # Mark anomalies
    df['Anomaly'] = abs(df['Temperature'] - mean) > 2 * std
    return df

def add_features(df):
    df['Rolling'] = df['Temperature'].rolling(12).mean()

    mean = df['Temperature'].mean()
    std = df['Temperature'].std()

    df['Anomaly'] = abs(df['Temperature'] - mean) > 2 * std
    return df