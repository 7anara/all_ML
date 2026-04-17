import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from mysite.front.bank_front import bank_check
from mysite.front.student_front import student_check
from mysite.front.avocado_front import avocado_check
from mysite.front.diabet_front import diabetes_check
from mysite.front.titanic_front import titanic_check



with st.sidebar:
    name = st.radio('ML Models', ['Info', 'Student', 'Titanic', 'Bank', 'Diabetes', 'Avocado'])

if name == 'Info':
    st.title('Welcome')
    st.text('Bank - банковская аналитика')
    st.text('Student - предсказание успеваемости студентов')
    st.text('Avocado - предсказание цен авокадо')
    st.text('Diabetes - диагностика')
    st.text('Titanic - Выживаемость на титанике')





elif name == 'Bank':
    bank_check()

elif name == 'Student':
    student_check()

elif name == 'Avocado':
    avocado_check()

elif name == 'Diabetes':
    diabetes_check()

elif name == 'Titanic':
    titanic_check()

