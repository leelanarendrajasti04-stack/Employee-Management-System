import requests as req
import streamlit as st

name = st.text_input("Enter your name:")
age = st.number_input("Enter your age:", min_value=0, max_value=120, step=1)
role = st.selectbox("Select your role:", ["Admin","manager", "employee"])
register = st.button("Register")

if register:
    payload  = {
        "name": name,
        "age": age,
        "role": role
    }


    res = req.post("http://127.0.0.1:8000/post", json= payload)



    if res.status_code == 200:
        st.write((res.json()))