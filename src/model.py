from sklearn.linear_model import LinearRegression

def train_model(df):
    df['Year'] = df['Date'].dt.year

    X = df[['Year']]
    y = df['Temperature']

    model = LinearRegression()
    model.fit(X, y)

    print("✅ Model trained successfully")

    return model