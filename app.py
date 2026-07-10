print("hello_world")
import pandas as pd
df=pd.read_csv("C:\\Users\\Administrator\\Desktop\\python\\cyber.py\\Phising_Detection_Dataset.csv")
df.tail()
df.head()
df.info()
df.describe()
df.shape
df.isnull().sum()
df["Phising"].value_counts()
X = df.drop("Phising", axis=1)

y = df["Phising"]


import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


import streamlit as st

st.title("CyberGuard AI")

url = st.text_input("Enter URL")
if st.button("Check URL"):
    prediction = model.predict(features)

    st.write(prediction)

if prediction == 1:
    st.success("Legitimate Website")

else:
    st.error("Phishing Website")

st.title("Title")
st.header("Header")
st.subheader("Subheader")
st.text("Plain text")
st.markdown("**Bold**, *Italic*, `Code`")