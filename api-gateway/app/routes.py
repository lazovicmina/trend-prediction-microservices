from fastapi import APIRouter, HTTPException
import requests
import os


router = APIRouter()


MODEL_SERVIS_URL = os.getenv("MODEL_SERVIS_URL", "http://127.0.0.1:8001")


def pozovi_model_servis(method: str, path: str, **kwargs):
    try:
        url = f"{MODEL_SERVIS_URL}{path}"
        r = requests.request(method, url, **kwargs)
        r.raise_for_status()
        return r.json()

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/modeli/treniraj")
def treniraj_model(model: str = "linear"):

    return pozovi_model_servis(
        "POST",
        "/modeli/treniraj",

        params={"model": model}
    )


@router.get("/modeli/metrike")
def vrati_metrike():

    return pozovi_model_servis(
        "GET",
        "/modeli/metrike"
    )


@router.post("/modeli/predvidi")
def predvidi(payload: dict):

    return pozovi_model_servis(
        "POST",
        "/modeli/predvidi",
        json=payload
    )
