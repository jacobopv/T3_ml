from pathlib import Path
import joblib
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(
    title="API Predicción de Precios de Viviendas",
    description="Predice el precio estimado en COP según la superficie en metros cuadrados (m²).",
    version="1.0.0",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "linear_model.joblib"

if not MODEL_PATH.exists():
    raise RuntimeError(
        f"No se encontró el modelo en {MODEL_PATH}. Ejecuta primero train.py."
    )

model = joblib.load(MODEL_PATH)


class ViviendaRequest(BaseModel):
    area_m2: float = Field(
        ..., gt=0, le=10000, description="Superficie de la vivienda en metros cuadrados"
    )


class PrediccionResponse(BaseModel):
    area_m2: float
    precio_estimado_cop: float


@app.get("/predict", response_model=PrediccionResponse, summary="Predecir precio (GET)")
def predecir_get(
    area_m2: float = Query(
        ..., gt=0, le=10000, description="Superficie en m² (ejemplo: 100)"
    )
):
    prediccion = float(model.predict([[area_m2]])[0])
    return PrediccionResponse(
        area_m2=area_m2,
        precio_estimado_cop=round(prediccion, 2),
    )


@app.post("/predict", response_model=PrediccionResponse, summary="Predecir precio (POST)")
def predecir_post(datos: ViviendaRequest):
    try:
        prediccion = float(model.predict([[datos.area_m2]])[0])
        return PrediccionResponse(
            area_m2=datos.area_m2,
            precio_estimado_cop=round(prediccion, 2),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))