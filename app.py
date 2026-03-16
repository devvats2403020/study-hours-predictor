import streamlit as st
import joblib

# load model
model = joblib.load("model.pkl")

st.title("Exam Score Predictor")

hours = st.number_input("Enter Daily Study Hours", min_value=0.0, max_value=12.0)

if st.button("Predict"):
    prediction = model.predict([[hours]])
    score = int(prediction[0])

    if score >= 90:
        grade = "A"
    elif score >= 75:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "Fail"

    st.write("Predicted Score:", score)
    st.write("Grade:", grade)
