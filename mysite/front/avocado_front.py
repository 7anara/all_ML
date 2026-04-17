import streamlit as st
import requests

def avocado_check():
    st.title('Avocado Ripeness')
    api_url = 'http://127.0.0.1:8000/avocado/'

    firmness = st.number_input('Firmness:', format='%.1f', key='avo_firm')
    hue = st.number_input('Hue:', value=0, key='avo_hue')
    saturation = st.number_input('Saturation:', value=0, key='avo_sat')
    brightness = st.number_input('Brightness:', value=0, key='avo_bright')
    sound_db = st.number_input('Sound DB:', value=0, key='avo_sound')
    weight_g = st.number_input('Weight G:', value=0, key='avo_weight')
    size_cm3 = st.number_input('Size CM3:', value=0, key='avo_size')
    color_category = st.selectbox('Color Category:', ('black', 'green', 'dark green', 'purple'), key='avo_color')

    avocado_data = {
        'firmness': firmness,
        'hue': hue,
        'saturation': saturation,
        'brightness': brightness,
        'sound_db': sound_db,
        'weight_g': weight_g,
        'size_cm3': size_cm3,
        'color_category': color_category
    }

    if st.button('Predict Avocado', key='avo_btn'):
        try:
            answer = requests.post(api_url, json=avocado_data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f"Predict: {result.get('predicted_ripeness')}")
            else:
                st.error(f'Error: {answer.status_code}')
        except requests.exceptions.RequestException:
            st.error('Failed to connect to Avocado API')