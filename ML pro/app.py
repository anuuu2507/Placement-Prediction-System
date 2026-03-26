import streamlit as st
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.title("Placement Prediction System")

# -------- INPUTS -------- #

# Gender
gender = st.selectbox("Gender", ["Female", "Male"])
gender = 0 if gender == "Female" else 1

# 10th Board
board10 = st.selectbox("10th Board", ["CBSE", "ICSE", "State Board"])
if board10 == "CBSE":
    board10 = 0
elif board10 == "ICSE":
    board10 = 1
else:
    board10 = 2

# 10th Marks
marks10 = st.number_input("10th Marks", 0.0, 100.0)

# 12th Board
board12 = st.selectbox("12th Board", ["CBSE", "ICSE", "State Board"])
if board12 == "CBSE":
    board12 = 0
elif board12 == "ICSE":
    board12 = 1
else:
    board12 = 2

# 12th Marks
marks12 = st.number_input("12th Marks", 0.0, 100.0)

# Stream
stream = st.selectbox("Stream", ["CSE", "ECE", "Mechanical", "Civil"])
if stream == "CSE":
    stream = 0
elif stream == "ECE":
    stream = 1
elif stream == "Mechanical":
    stream = 2
else:
    stream = 3

# CGPA
cgpa = st.slider("CGPA", 0.0, 10.0)

# Internship
internship = st.selectbox("Internship", ["No", "Yes"])
internship = 1 if internship == "Yes" else 0

# Interview
interview = st.selectbox("Interview", ["No", "Yes"])
interview = 1 if interview == "Yes" else 0

# Skills
communication = st.slider("Communication Skills", 0, 10)
analytical = st.slider("Analytical Skills", 0, 10)
domain = st.slider("Domain Knowledge", 0, 10)
coding = st.slider("Coding Skills", 0, 10)

# -------- PREDICTION -------- #

if st.button("Predict"):
    input_data = [
        gender,
        board10,
        marks10,
        board12,
        marks12,
        stream,
        cgpa,
        internship,
        interview,
        communication,
        analytical,
        domain,
        coding
    ]

    result = model.predict([input_data])

    if result[0] == 1:
        st.success("Placed ✅")
    else:
        st.error("Not Placed ❌")