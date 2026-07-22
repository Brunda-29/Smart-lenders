import streamlit as st
import pickle
import pandas as pd

with open("loan_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("🏦 Smart Lender - Loan Prediction")
gender=st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])

dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])

education = st.selectbox("Education", ["Graduate", "Not Graduate"])

self_employed = st.selectbox("Self Employed", ["Yes", "No"])
applicant_income = st.number_input("Applicant Income", min_value=0)

coapplicant_income = st.number_input("Coapplicant Income", min_value=0)

loan_amount = st.number_input("Loan Amount", min_value=0)

loan_amount_term = st.number_input("Loan Amount Term", min_value=0)

credit_history = st.selectbox("Credit History", [1.0, 0.0])

property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])
gender = 1 if gender == "Male" else 0
married = 1 if married == "Yes" else 0

dependents = {"0": 0, "1": 1, "2": 2, "3+": 3}[dependents]

education = 0 if education == "Graduate" else 1

self_employed = 1 if self_employed == "Yes" else 0

property_area = {
    "Rural": 0,
    "Semiurban": 1,
    "Urban": 2
}[property_area]
if st.button("Predict Loan Status"):

    input_data = [[
        gender,
        married,
        dependents,
        education,
        self_employed,
        applicant_income,
        coapplicant_income,
        loan_amount,
        loan_amount_term,
        credit_history,
        property_area
    ]]

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("🎉 Loan Approved")
    else:
        st.error("❌ Loan Rejected")
        # st.set_page_config(page_title="Smart Lender", page_icon="🏦", layout="centered")

# st.title("🏦 Smart Lender - Loan Prediction")
# st.write("Enter the applicant details below to predict loan approval.")