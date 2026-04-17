import streamlit as st
import requests

def bank_check():
    st.title('Bank Loan Prediction')
    api_url = 'http://127.0.0.1:8000/predict/predict/'

    person_age = st.number_input('Age:', value=25, min_value=0, key='bank_age')
    person_income = st.number_input('Income:', value=50000, min_value=0, key='bank_income')
    person_emp_exp = st.number_input('Employment Experience (years):', value=2, min_value=0, key='bank_exp')
    loan_amnt = st.number_input('Loan Amount:', value=10000, min_value=0, key='bank_loan')
    loan_int_rate = st.number_input('Loan Interest Rate:', value=10.0, format='%.1f', key='bank_rate')
    loan_percent_income = st.number_input('Loan Percent Income:', value=0.2, format='%.2f', key='bank_percent')
    cb_person_cred_hist_length = st.number_input('Credit History Length:', value=3, min_value=0, key='bank_hist')
    credit_score = st.number_input('Credit Score:', value=600, min_value=0, key='bank_score')

    person_gender = st.selectbox('Gender:', ['male', 'female'], key='bank_gender')
    person_education = st.selectbox('Education:', ['Bachelor', 'Doctorate', 'High School', 'Master', 'Associate'], key='bank_edu')
    person_home_ownership = st.selectbox('Home Ownership:', ['MORTGAGE', 'OTHER', 'OWN', 'RENT'], key='bank_home')
    loan_intent = st.selectbox('Loan Intent:', ['EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE', 'DEBTCONSOLIDATION'], key='bank_intent')
    previous_loan_defaults_on_file = st.selectbox('Previous Loan Defaults:', ['Yes', 'No'], key='bank_default')

    credit_data = {
        "person_age": int(person_age),
        "person_income": int(person_income),
        "person_emp_exp": int(person_emp_exp),
        "loan_amnt": int(loan_amnt),
        "loan_int_rate": float(loan_int_rate),
        "loan_percent_income": float(loan_percent_income),
        "cb_person_cred_hist_length": int(cb_person_cred_hist_length),
        "credit_score": int(credit_score),
        "person_gender": person_gender,
        "person_education": person_education,
        "person_home_ownership": person_home_ownership,
        "loan_intent": loan_intent,
        "previous_loan_defaults_on_file": previous_loan_defaults_on_file
    }

    if st.button('Predict Loan', key='bank_btn'):
        try:
            response = requests.post(api_url, json=credit_data, timeout=10)
            if response.status_code == 200:
                result = response.json()
                if result.get('approved'):
                    st.success('Loan Approved (True)')
                else:
                    st.error('Loan Rejected (False)')
        except requests.exceptions.RequestException as e:
            st.error(f'Connection Error: {e}')