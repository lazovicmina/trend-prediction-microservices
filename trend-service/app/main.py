from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
import joblib
import os


from app.trainer import treniraj_model


app = FastAPI(title="Servis za predviđanje trendova", version="5.0.0")

PUTANJA_MODELA = "app/model.joblib"
PUTANJA_METRIKA = "app/metrics.joblib"


class ZahtevPredikcije(BaseModel):

    store: int = Field(..., ge=1)
    dept: int = Field(..., ge=1)
    is_holiday: int = Field(0, ge=0, le=1)
    month: int = Field(..., ge=1, le=12)
    day_of_week: int = Field(..., ge=0, le=6)

    sales_last_7_days: float = Field(..., ge=0)


class OdgovorPredikcije(BaseModel):
    predicted_sales: float


@app.get("/")
def status():
    return {"servis": "trend-service", "status": "radi"}


@app.post("/modeli/treniraj")
def treniraj(model: str = Query("linear", pattern="^(linear|rf)$")):

    try:
        return treniraj_model(model)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/modeli/metrike")
def metrike():

    if not os.path.exists(PUTANJA_METRIKA):
        raise HTTPException(status_code=400, detail="Model još nije treniran.")
    return joblib.load(PUTANJA_METRIKA)


@app.post("/modeli/predvidi", response_model=OdgovorPredikcije)
def predvidi(req: ZahtevPredikcije):

    if not os.path.exists(PUTANJA_MODELA):
        raise HTTPException(
            status_code=400,
            detail="Model nije treniran. Pokrenite /modeli/treniraj."
        )

    sacuvan = joblib.load(PUTANJA_MODELA)
    model = sacuvan["model"]

    X = [[
        req.store,
        req.dept,
        req.is_holiday,
        req.month,
        req.day_of_week,
        req.sales_last_7_days
    ]]

    pred = model.predict(X)[0]
    return {"predicted_sales": float(pred)}
