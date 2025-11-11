import streamlit as st  
from fruit_manager import *

st.title("Dasboard de la plantation 🍎🍌🍇")

inventaire = ouvrir_inventaire()
prix = ouvrir_prix()
tresorerie = ouvrir_tresorerie()

st.header("Trésorerie actuelle")
st.metric(label="Trésorerie disponible (euros)", value=f"{tresorerie:.2f} €")

st.header("Inventaire des fruits")
st.table(inventaire)