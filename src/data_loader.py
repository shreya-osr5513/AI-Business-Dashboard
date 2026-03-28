import pandas as pd
def load_data():
    df=pd.read_csv("data/sales.csv", encoding='latin1')
    df['Order Date']=pd.to_datetime(df['Order Date'], errors='coerce')
    df = df.dropna()

    return df