from fastapi import APIRouter
import joblib
from mysite.db.schema import StudentSchema

model = joblib.load('mysite/pkl/student_models_pkl')
scaler = joblib.load('mysite/pkl/student_scalers_pkl')

student_router = APIRouter(prefix='/student', tags=['Student'])


@student_router.post('/')
async def student_predict(student: StudentSchema):
    student_dict = student.model_dump()

    gender1_0 = [1 if student_dict['gender'] == 'male' else 0]

    race = student_dict['race_ethnicity']
    race1_0 = [
        1 if race == 'group B' else 0,
        1 if race == 'group C' else 0,
        1 if race == 'group D' else 0,
        1 if race == 'group E' else 0,
    ]

    parental = student_dict['parental']
    parental1_0 = [
        1 if parental == "bachelor's degree" else 0,
        1 if parental == "high school" else 0,
        1 if parental == "master's degree" else 0,
        1 if parental == "some college" else 0,
        1 if parental == "some high school" else 0,
    ]

    lunch1_0 = [1 if student_dict['lunch'] == 'standard' else 0]

    test1_0 = [1 if student_dict['test'] == 'none' else 0]

    data = (
        [student_dict['math_score'], student_dict['reading_score']]
        + gender1_0 + race1_0 + parental1_0 + lunch1_0 + test1_0
    )

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]
    return {'writing_score': round(pred, 2)}


