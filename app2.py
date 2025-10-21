import streamlit as st
import pickle
import numpy as np
# loading model from pickle file
model=pickle.load(open('LinearRegression_model.pkl','rb'))

# app title and description

st.set_page_config(page_title="🏡 California House Price Predictor", layout="centered")
st.title("🏡 California House Price Predictor")
st.write("""
This app predicts **median house prices** based on housing and population characteristics.  
Adjust the feature values below and click **Predict Price** to see the estimated value.
""")

# feature input section

st.subheader("Enter the features name:")
col1,col2=st.columns(2)

with col1:
    MedInc = st.number_input("Median Income (in 10k $):", min_value=0.0, step=0.1)
    HouseAge = st.number_input("House Age (in years):", min_value=0.0, step=1.0)
    AveRooms = st.number_input("Average Number of Rooms:", min_value=0.0, step=0.1)
    AveBedrms = st.number_input("Average Number of Bedrooms:", min_value=0.0, step=0.1)


with col2:
    Population = st.number_input("Population:", min_value=0.0, step=10.0)
    AveOccup = st.number_input("Average Occupancy:", min_value=0.0, step=0.1)
    Latitude = st.number_input("Latitude:", min_value=30.0, max_value=45.0, step=0.01)
    Longitude = st.number_input("Longitude:", min_value=-125.0, max_value=-110.0, step=0.01)


# converting all features into a feature array
features=np.array([['MedInc','HouseAge','AveRooms','AveBedrms','Population','AveOccup','Latitude','Longitude']])

# prediction section



if st.button("🔮 Predict House Price"):
    prediction=model.predict(features)
    st.success(f"🏠 Estimated Median House Price: ${prediction[0]:,.2f}")

#footer
st.markdown("------")
st.caption("Made with ❤️ by Om ")