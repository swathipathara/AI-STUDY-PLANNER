import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("AIzaSyBde8UgaF-R2FfZIy-AL5dGkkyqQRzpWBM"))

# Load Gemini Model
model = genai.GenerativeModel("models/gemini-2.5-flash")

# Streamlit Page Config
st.set_page_config(
    page_title="AI Daily Study Planner",
    page_icon="📘"
)

# App Title
st.title("📘 AI Daily Study Planner")
st.write("Generate a personalized daily study plan using Gemini Generative AI")

# User Inputs
goal = st.text_input("🎯 Enter your learning goal")
hours = st.slider("⏰ Study hours per day", 1, 10, 2)
level = st.selectbox(
    "📊 Your skill level",
    ["Beginner", "Intermediate", "Advanced"]
)

# Generate Button
if st.button("Generate Study Plan"):
    if goal.strip() == "":
        st.warning("Please enter a learning goal")
    else:
        prompt = f"""
        Create a clear and simple daily study plan.

        Learning Goal: {goal}
        Skill Level: {level}
        Available Time: {hours} hours per day

        Instructions:
        - Give hour-wise schedule
        - Use simple language
        - Provide practical tasks
        """

        response = model.generate_content(prompt)

        st.subheader("📅 Your AI Generated Study Plan")
        st.write(response.text)
