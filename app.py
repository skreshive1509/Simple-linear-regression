import streamlit as st
import joblib
import numpy as np

model = joblib.load('house_price_model.pkl')

st.title("🏠 House Price Predictor")
st.write("Enter property details to estimate the price:")

area = st.slider("Area (sq ft)", 500, 5000, 1500)
bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10, value=3)
bathrooms = st.number_input("Bathrooms", min_value=1, max_value=5, value=2)
stories = st.selectbox("Stories", [1, 2, 3])
parking = st.slider("Parking Spaces", 0, 5, 1)

features = np.array([[area, bedrooms, bathrooms, stories, parking]])

if st.button("Predict Price"):
    prediction = model.predict(features)
    st.success(f"Estimated Price: ₹{prediction[0]:,.2f}")