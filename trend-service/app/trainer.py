import requests
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


import os
DATA_SERVIS_URL = os.getenv(
    "DATA_SERVIS_URL",
    "http://127.0.0.1:8002/dataset?limit=5000"
)


PUTANJA_MODELA = "app/model.joblib"
PUTANJA_METRIKA = "app/metrics.joblib"


def ucitaj_podatke():

    r = requests.get(DATA_SERVIS_URL, timeout=30)
    r.raise_for_status()
    df = pd.DataFrame(r.json())

    y = df["Weekly_Sales"]
    x = df.drop(columns=["Weekly_Sales"])

    if "IsHoliday" in x.columns:
        x["IsHoliday"] = x["IsHoliday"].astype(int)

    return x, y


def napravi_model(ime_modela: str):

    if ime_modela == "linear":

        return Pipeline([
            ("scaler", StandardScaler(with_mean=False)),
            ("model", LinearRegression())
        ])

    if ime_modela == "rf":
        return RandomForestRegressor(
            n_estimators=200,
            random_state=42,
            n_jobs=-1
        )

    raise ValueError("Nepoznat model. Koristite 'linear' ili 'rf'.")


def treniraj_model(ime_modela: str = "linear"):

    x, y = ucitaj_podatke()

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42
    )

    model = napravi_model(ime_modela)
    model.fit(x_train, y_train)

    preds = model.predict(x_test)

    mae = float(mean_absolute_error(y_test, preds))
    rmse = float(mean_squared_error(y_test, preds) ** 0.5)

    joblib.dump({"model_name": ime_modela, "model": model}, PUTANJA_MODELA)
    joblib.dump(
        {"model_name": ime_modela, "mae": mae, "rmse": rmse},
        PUTANJA_METRIKA
    )

    return {
        "poruka": "Model istreniran",
        "model": ime_modela,
        "mae": mae,
        "rmse": rmse
    }
