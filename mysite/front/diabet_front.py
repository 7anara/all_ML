import streamlit as st
import requests

def diabetes_check():
    st.title("Diabetes Predictor")
    api_url = "http://127.0.0.1:8000/predict/"

    pregnancies = st.number_input('Pregnancies', value=0, key='diab_preg')
    glucose = st.number_input('Glucose', value=0, key='diab_gluc')
    blood_pressure = st.number_input('Blood Pressure', value=0, key='diab_bp')
    skin_thickness = st.number_input('Skin Thickness', value=0, key='diab_skin')
    insulin = st.number_input('Insulin', value=0.0, key='diab_ins')
    bmi = st.number_input('BMI', value=0.0, key='diab_bmi')
    diabetes_pedigree_function = st.number_input('Diabetes Pedigree Function', value=0.0, format="%.3f", key='diab_ped')
    age = st.number_input('Age', value=0, key='diab_age')

    data = {
        "Pregnancies": pregnancies,
        "Glucose": glucose,
        "BloodPressure": blood_pressure,
        "SkinThickness": skin_thickness,
        "Insulin": insulin,
        "BMI": bmi,
        "DiabetesPedigreeFunction": diabetes_pedigree_function,
        "Age": age
    }

    if st.button('Predict Diabetes', key='diabet_btn'):
        try:
            answer = requests.post(api_url, json=data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f"Prediction: {result['prediction']}")
        except requests.exceptions.RequestException:
            st.error("Failed to connect to FastAPI")