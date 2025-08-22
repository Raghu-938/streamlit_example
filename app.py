import streamlit as st
import pickle
import numpy as np


model=pickle.load(open("model.pkl","rb"))

print("Enter flower measurements")

sepal_length=st.number_input("sepal length:",value=5.0)
sepal_width=st.number_input("sepal width:",value=3.0)
petal_length=st.number_input("petal length:",value=1.5)
petal_width=st.number_input("petal width:",value=0.2)

if st.button("predict"):
    prediction=model.predict(np.array([[sepal_length,sepal_width,petal_length,petal_width]]))
    species=["Setosa", "Versicolor", "Virginica"]
    st.success(f"Predicted Species: {species[int(prediction[0])]}")

