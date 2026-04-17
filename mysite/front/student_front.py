import streamlit as st
import requests

def student_check():
    st.title('Student Writing Score Predictor')
    api_url = "http://127.0.0.1:8000/predict"

    gender = st.selectbox('Пол: ', ['male', 'female'], key='stud_gender')
    race = st.selectbox('Группа', ['group A', 'group B', 'group C', 'group D', 'group E'], key='stud_race')
    parental = st.selectbox('Образование', ["bachelor's degree", "high school", "master's degree", "some college", "some high school", "associate's degree"], key='stud_edu')
    lunch = st.selectbox('Обед: ', ['standard', 'free/reduced'], key='stud_lunch')
    test = st.selectbox('Тест: ', ['completed', 'none'], key='stud_test')
    math_score = st.number_input('Баллы по математике: ', value=0, key='stud_math')
    reading_score = st.number_input('Баллы по reading: ', value=0, key='stud_read')

    student_data = {
        "gender": gender,
        "race_ethnicity": race,
        "parental": parental,
        "lunch": lunch,
        "test": test,
        "math_score": math_score,
        "reading_score": reading_score,
    }

    if st.button('Check Student Score', key='stud_btn'):
        try:
            answer = requests.post(api_url, json=student_data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f'Результат: {result.get("writing_score")}')
        except requests.exceptions.RequestException:
            st.error('Не удалось подключиться к API')