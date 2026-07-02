import pandas as pd
from pathlib import Path


DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "train.csv"


def get_dataset():

    df = pd.read_csv(DATA_PATH)

    df["Date"] = pd.to_datetime(df["Date"])

    df["month"] = df["Date"].dt.month
    df["day_of_week"] = df["Date"].dt.dayofweek

    df = df.sort_values(by=["Store", "Dept", "Date"])

    df["sales_last_7_days"] = (
        df.groupby(["Store", "Dept"])["Weekly_Sales"]
          .transform(lambda x: x.rolling(window=7, min_periods=1).mean())
    )

    df = df.fillna(0)

    df = df.drop(columns=["Date"])

    return df
