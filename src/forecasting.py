from statsmodels.tsa.arima.model import ARIMA

def forecast(df):
    model = ARIMA(df['Temperature'], order=(2,1,2))
    model_fit = model.fit()

    forecast_obj = model_fit.get_forecast(steps=24)

    forecast = forecast_obj.predicted_mean
    conf_int = forecast_obj.conf_int()

    return forecast, conf_int
from statsmodels.tsa.arima.model import ARIMA

def forecast(df):
    model = ARIMA(df['Temperature'], order=(1,1,1))  # simpler model
    model_fit = model.fit()

    forecast_obj = model_fit.get_forecast(steps=24)

    forecast = forecast_obj.predicted_mean
    conf_int = forecast_obj.conf_int()

    return forecast, conf_int