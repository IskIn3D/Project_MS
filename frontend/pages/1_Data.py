import requests
import pandas as pd
import numpy as np
import streamlit as st

st.title('Data')
st.set_page_config(page_title="Data", layout='wide')

f = st.file_uploader('Загрузить файл')
if f:
    df = pd.read_csv(f, header=None, names=['H', 'V'])
    df = df[~df['V'].isna()]
    requests.post(
        'http://localhost:8000/upload_data',
        json={'filename': f.name, 'H': list(df['H']), 'V': list(df['V'])},
    )
    st.success(f.name)

sources = requests.get(
    'http://localhost:8000/get_sources',
)
name = st.selectbox('Files in data', *sources.json()['sources']) if sources else None

if name:
    data = requests.post(
        'http://localhost:8000/get_data',
        json={'filename': name},
    ).json()
    st.write(name)
    df = pd.DataFrame(data)
    st.dataframe(df.head(20))
    st.session_state.soursce = name
    st.session_state.df = df