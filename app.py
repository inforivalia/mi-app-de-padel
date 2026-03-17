import streamlit as st
import pandas as pd

st.title("🏆 SportStats: Padel & Más")

# Registro
st.header("1. Crear Cuenta")
nombre = st.text_input("Tu Apodo")
mail = st.text_input("Tu Email")

if st.button("Guardar Registro"):
    if nombre and mail:
        st.success(f"¡Bienvenido {nombre}! Registro guardado.")
        # Aquí después conectaremos la base de datos real
    else:
        st.error("Completá los campos")

st.divider()

# Sección de Partidos (Un adelanto de lo que viene)
st.header("2. Cargar Partido")
st.write("Próximamente: Elegí rival y validá el resultado.")
