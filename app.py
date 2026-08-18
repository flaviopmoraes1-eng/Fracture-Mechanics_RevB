import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(
    page_title="Fracture Mechanics App",
    page_icon="⚙️",
    layout="wide"
)

st.title("Fracture Mechanics Calculator - By Moraes")
st.markdown("---")
# Adicionar foto
st.image("images/minha_foto.jpg", width=400)
st.markdown("---")
# Sidebar
st.sidebar.header("Parameters")

# Main content
col1, col2 = st.columns(2)

with col1:
    st.subheader("Input Data")
    
    stress = st.number_input("Stress (MPa)", value=0.0, format="%.4f")
    temperature = st.number_input("Temperature (°C)", value=0.0, format="%.4f")
    time = st.number_input("Time (hours)", value=0.0, format="%.4f")

with col2:
    st.subheader("Results")
    
    if st.button("Calculate", use_container_width=True):
        st.success("Calculation completed!")
        st.info(f"Stress: {stress:.2f} MPa")
        st.info(f"Temperature: {temperature:.2f} °C")
        st.info(f"Time: {time:.2f} hours")
    else:
        st.info("Fill the input data and click Calculate")

st.markdown("---")
st.markdown("Built with Streamlit 🎈")
