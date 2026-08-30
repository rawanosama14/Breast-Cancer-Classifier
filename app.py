import streamlit as st
import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

df = pd.read_csv("Breast_cancer.csv")  
df = df.drop(columns=['Unnamed: 32', 'id'])

st.title("Breast Cancer Prediction App 🩺")
st.write("Fill in the tumor features to predict whether it is malignant or benign.")

X = df.drop('diagnosis', axis=1)
y = df['diagnosis'].map({'M': 1, 'B': 0})

# تدريب الموديل جوه الأب
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

input_values = []

for col in X.columns:
    value = st.number_input(f"{col}", value=float(X[col].mean()), min_value=0.0)
    input_values.append(value)

if st.button("Predict"):
    input_array = np.array([input_values])
    prediction = model.predict(input_array)

    if prediction[0] == 1:
        st.error("Prediction: Malignant Cancer ❌")
    else:
        st.success("Prediction: Benign Cancer ✅")
