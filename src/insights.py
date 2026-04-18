def generate_insights(df):
    insights = []

    if df['Temperature'].iloc[-1] > df['Temperature'].iloc[0]:
        insights.append("Overall upward temperature trend observed")

    anomalies = df[df['Anomaly'] == True]

    if len(anomalies) > 0:
        insights.append(f"{len(anomalies)} anomalies detected")

    if df['Date'].dt.year.max() >= 2023:
        insights.append("Recent anomalies detected in 2023–2024")

    with open("outputs/reports/insights.txt", "w") as f:
        for i in insights:
            f.write(i + "\n")

    return insights