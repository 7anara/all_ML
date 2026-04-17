import streamlit as st
import requests

def titanic_check():
    st.title("Predict Titanic Survival")
    api_url = "http://127.0.0.1:8000/predict"

    p_class = st.number_input('Class:', value=0, key='tit_class')
    gender = st.selectbox('Gender:', ['Male', 'Female'], key='tit_gender')
    age = st.number_input('Age:', value=0, key='tit_age')
    sib_sp = st.number_input('SibSp:', value=0, key='tit_sib')
    parch = st.number_input('Parch:', value=0, key='tit_parch')
    fare = st.number_input('Fare:', key='tit_fare')
    embarked = st.selectbox('Embarked:', ['C', 'Q', 'S'], key='tit_emb')

    person = {
        'p_class': p_class,
        'gender': gender,
        'age': age,
        'sib_sp': sib_sp,
        'parch': parch,
        'fare': fare,
        'embarked': embarked,
    }

    if st.button('Predict Survival', key='titanic_btn'):
        try:
            answer = requests.post(api_url, json=person, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f"Result: {result.get('result')}")
        except requests.exceptions.RequestException:
            st.error('Failed to connect to API')