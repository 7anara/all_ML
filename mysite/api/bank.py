from fastapi import APIRouter
import joblib
from mysite.db.schema import LoanPredictSchema

model = joblib.load('mysite/pkl/loan_model.pkl')
scaler = joblib.load('mysite/pkl/loan_scaler.pkl')

bank_router = APIRouter(prefix='/bank', tags=['Bank'])


@bank_router.post('/')
async def chek_loan_account(loan: LoanPredictSchema):
    loan_dict = loan.dict()

    gender = loan_dict.pop('person_gender')
    gender_1_0 = [1 if gender == 'male' else 0]

    education = loan_dict.pop('person_education')
    education_1_0 = [
        1 if education == 'Bachelor' else 0,
        1 if education == 'Doctorate' else 0,
        1 if education == 'High School' else 0,
        1 if education == 'Master' else 0,
    ]

    home = loan_dict.pop('person_home_ownership')
    home_1_0 = [
        1 if home == 'OTHER' else 0,
        1 if home == 'OWN' else 0,
        1 if home == 'RENT' else 0,
    ]

    intent = loan_dict.pop('loan_intent')
    intent_1_0 = [
        1 if intent == 'EDUCATION' else 0,
        1 if intent == 'HOMEIMPROVEMENT' else 0,
        1 if intent == 'MEDICAL' else 0,
        1 if intent == 'PERSONAL' else 0,
        1 if intent == 'VENTURE' else 0,
    ]

    defaults = loan_dict.pop('previous_loan_defaults_on_file')
    defaults1_0 = [1 if defaults == 'Yes' else 0]

    loan_data = list(loan_dict.values()) + gender_1_0 + education_1_0 + home_1_0 + intent_1_0 + defaults1_0

    scaled_data = scaler.transform([loan_data])

    pred = model.predict(scaled_data)[0]

    proba = model.predict_proba(scaled_data)[0]
    probability = round(float(proba[1]), 2)

    return {
        "approved": bool(pred),
        "probability": probability
    }