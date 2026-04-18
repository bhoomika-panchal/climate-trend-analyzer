import pandas as pd
import os

def load_data(path):
    # Get project root directory
    base_dir = os.path.dirname(os.path.dirname(__file__))
    full_path = os.path.join(base_dir, path)

    print("📂 Loading file from:", full_path)

    df = pd.read_csv(full_path)
    return df
import pandas as pd
import os

def load_data():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    path = os.path.join(base_dir, "data", "raw", "climate.csv")

    print("📂 Loading from:", path)

    return pd.read_csv(path)