# Interactive Components

import streamlit as st

st.title("Student Information Form")
st.header("Enter Your Details")

name = st.text_input("Enter your name: ")
age = st.number_input("Enter your age: ", min_value=1, max_value=100)

marks = st.slider("Select your marks",0,100)

courses = ["BCA","BSc","BA","BCom","MSc","MCA","MBA"]
course = st.selectbox("Select your course: ", courses)

agree = st.checkbox("Iagree to the terms and conditions.")

gender = st.radio("Select your gender",["Male","Female","Others"])

if st.button("Submit"):
    st.write("Name: ", name)
    st.write("Age: ", age)
    st.write("Marks: ", marks)
    st.write("Course: ", course)
    st.write("Gender: ", gender)
    st.write("Agreed ?", agree)