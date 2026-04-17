import pandas as pd
from fastapi import APIRouter
import joblib
from mysite.db.schema import AvocadoSchema


model = joblib.load('mysite/pkl/avocado_model.pkl')
scaler = joblib.load('mysite/pkl/avocado_scaler.pkl')

avocado_router = APIRouter(prefix='/avocado', tags=['Avocado'])


@avocado_router.post('/')
def predict(data: AvocadoSchema):
    avocado_dict = data.dict()

    color = avocado_dict.pop('color_category')
    color_dark_green = 1 if color == "dark green" else 0
    color_green = 1 if color == "green" else 0
    color_purple = 1 if color == "purple" else 0

    input_df = pd.DataFrame([{
        "firmness": avocado_dict['firmness'],
        "hue": avocado_dict['hue'],
        "saturation": avocado_dict['saturation'],
        "brightness": avocado_dict['brightness'],
        "sound_db": avocado_dict['sound_db'],
        "weight_g": avocado_dict['weight_g'],
        "size_cm3": avocado_dict['size_cm3'],
        "color_category_dark green": color_dark_green,
        "color_category_green": color_green,
        "color_category_purple": color_purple
    }])

    num_cols = ['firmness', 'hue', 'saturation', 'brightness', 'sound_db', 'weight_g', 'size_cm3']
    input_df[num_cols] = scaler.transform(input_df[num_cols])

    prediction = model.predict(input_df)

    return {'predicted_ripeness': prediction[0]}