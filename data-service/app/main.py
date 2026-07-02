from fastapi import FastAPI, Query
from app.data_provider import get_dataset

app = FastAPI(title="Data Service", version="1.0.0")


@app.get("/")
def root():
    return {"service": "data-service", "status": "running"}


@app.get("/dataset")
def dataset(limit: int = Query(200, ge=1, le=5000)):

    df = get_dataset()

    df_small = df.head(limit)

    return df_small.to_dict(orient="records")
