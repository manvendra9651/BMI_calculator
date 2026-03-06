import streamlit as st

st.title("💪 BMI Calculator")

weight = st.number_input("Weight (kg)")
height = st.number_input("Height (meters)")

if st.button("Calculate BMI"):
    bmi = weight / (height ** 2)
    st.success(f"Your BMI is {bmi:.2f}")
