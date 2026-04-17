from fastapi import APIRouter
import joblib
import pandas as pd
from mysite.db.schema import DiabetPredictSchema

model = joblib.load('mysite/pkl/diabetes_model.pkl')
scaler = joblib.load('mysite/pkl/diabetes_scaler.pkl')

diabetes_router = APIRouter(prefix='/diabetes', tags=['Diabetes'])


@diabetes_router.post("/")
async def predict_diabetes(diabet: DiabetPredictSchema):

    df = pd.DataFrame([diabet.dict()])

    scaled_data = scaler.transform(df)

    prediction = model.predict(scaled_data)[0]
    probability = model.predict_proba(scaled_data)[0][1]

    result = "Diabetic" if prediction == 1 else "Not Diabetic"

    return {
        "prediction": result,
        "probability": float(probability)
    }