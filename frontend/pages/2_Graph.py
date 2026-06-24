import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.title('Оценка трафика')
st.set_page_config(page_title="Graph", layout='wide')

if "sigma" not in st.session_state:
    st.session_state.sigma = 1
if "alpha" not in st.session_state:
    st.session_state.alpha = 1

df = st.session_state.df

st.header("Web-трафик")
st.scatter_chart(df, x='Hour', y='Trafic')

with st.sidebar:
    st.session_state.alpha = st.slider("Прогноз на N недель вперед", 1, 10, st.session_state.alpha)
    st.session_state.sigma = st.text_input(label='Степень полинома', value=st.session_state.sigma)

st.header("Анализ роста Web-трафика")

fig = px.scatter(df, x="Hour", y="Trafic")
fp = np.polyfit(df["Hour"], df["Trafic"], int(st.session_state.sigma))
f = np.poly1d(fp)

x_line = np.linspace(df["Hour"].min(), df["Hour"].max() + 24*st.session_state.alpha, 500)
y_line = f(x_line)

fig.add_trace(go.Scatter(x=x_line, y=y_line, mode="lines", name=f"Polyfit (deg={st.session_state.sigma})"))
st.plotly_chart(fig, use_container_width=True)


expander = st.expander("DEBUG", expanded=True)
expander.text(st.session_state)