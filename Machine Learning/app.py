import streamlit as st
import pickle
import numpy as np

#Load the model
model = pickle.load(open(r'C:\Users\vedur\Gen AI & Agentic AI\Machine Learning\simple_linear_regression_model.pkl','rb'))

#Set the title of Streamlit app
st.title("Salary Prediction App")

#Add a brief description
st.write("This app predicts the salary based on years of experience using a simple linear regression model.")

# Add input widget for user to enter years of experience
years_experience = st.number_input("Enter Years of Experience", min_value = 0.0, max_value = 50.0, value = 1.0, step = 0.5)

# When the button is clicked, make predictions
if st.button("Predict Salary"):
    #Make the prediction using trained model
    experience_input = np.array(years_experience).reshape(-1,1)
    prediction = model.predict(experience_input)
    
    # Display the result
    st.success(f"The predicted salary for {years_experience} years of experience is: ${prediction[0,0]:.2f}")


#Display information about the model
st.write("The model was trained using the dataset of salaries & years of experience")