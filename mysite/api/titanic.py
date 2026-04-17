from fastapi import APIRouter
import uvicorn
import joblib
from mysite.db.schema import PersonSchema

model = joblib.load("mysite/pkl/titanic_model.pkl")
scaler = joblib.load("mysite/pkl/titanic_scaler.pkl")


titanic_router = APIRouter(prefix='/titanic', tags=['Titanic'])


@titanic_router.post("/")
async def predict(person: PersonSchema):
    person_dict = person.dict()

    gender = person_dict.pop('gender')
    gender1_0 = [
        1 if gender == 'female' else 0
    ]

    embarked = person_dict.pop('embarked')
    embarked1_0 = [
        1 if embarked == 'Q' else 0,
        1 if embarked == 'S' else 0,
    ]

    person_data = list(person_dict.values()) + gender1_0 + embarked1_0
    scaler_data = scaler.transform([person_data])
    pred = model.predict(scaler_data)[0]
    return {"result": "alive" if  int(pred) == 1 else "not alive"}

