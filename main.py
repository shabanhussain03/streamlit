# app.py
import streamlit as st

# Title of the app
st.title("Hello Streamlit 👋")

# Add a header
st.header("This is a simple Streamlit App")

# Add some text
st.write("Streamlit lets you build web apps for data science and machine learning easily!")

# Take user input
name = st.text_input("Enter your name:")

# Button
if st.button("Say Hello"):
    st.success(f"Hello, {name}! Welcome to Streamlit 🎉")

# Slider
age = st.slider("Select your age", 1, 100, 18)
st.write(f"Your age is: {age}")

# Checkbox
if st.checkbox("Show secret message"):
    st.info("🚀 Streamlit is super easy to use!")
