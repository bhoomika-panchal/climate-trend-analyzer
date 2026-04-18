import plotly.graph_objects as go
import pandas as pd

def plot_all(df, forecast, conf_int):
    fig = go.Figure()

    # 📊 Actual temperature
    fig.add_trace(go.Scatter(
        x=df['Date'],
        y=df['Temperature'],
        name='Temperature',
        mode='lines'
    ))

    # 📈 Trend
    fig.add_trace(go.Scatter(
        x=df['Date'],
        y=df['Rolling'],
        name='Trend',
        mode='lines'
    ))

    # 🚨 Anomalies
    anomalies = df[df['Anomaly'] == True]

    fig.add_trace(go.Scatter(
        x=anomalies['Date'],
        y=anomalies['Temperature'],
        mode='markers',
        name='Anomalies'
    ))

    # 🔮 Forecast dates
    future_dates = pd.date_range(
        start=df['Date'].iloc[-1],
        periods=len(forecast),
        freq='ME'
    )

    # 🔮 Forecast line
    fig.add_trace(go.Scatter(
        x=future_dates,
        y=forecast,
        name='Forecast',
        mode='lines',
        line=dict(dash='dash')
    ))

    # 📉 Confidence interval
    fig.add_trace(go.Scatter(
        x=future_dates,
        y=conf_int.iloc[:, 0],
        line=dict(width=0),
        showlegend=False
    ))

    fig.add_trace(go.Scatter(
        x=future_dates,
        y=conf_int.iloc[:, 1],
        fill='tonexty',
        name='Confidence Interval',
        line=dict(width=0)
    ))

    # 🎯 Layout
    fig.update_layout(
        title="Climate Trend Analysis with Forecast",
        xaxis_title="Date",
        yaxis_title="Temperature",
        legend_title="Legend"
    )
    
    fig.write_html("outputs/PLOTS/forecast.html")
    fig.show()
