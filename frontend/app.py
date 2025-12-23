import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from backend.auth.auth_utils import create_user, authenticate_user
from services.document_loader import extract_text
from services.quiz_generator import generate_quiz
from services.llm_quiz_generator import generate_ai_quiz
from utils.analytics import calculate_stats
from backend.config import USE_LLM

st.set_page_config(page_title="FlashQuiz+")

if "token" not in st.session_state:
    st.session_state.token = None

menu = st.sidebar.selectbox("Menu", ["Signup", "Login", "Quiz"])

# SIGNUP
if menu == "Signup":
    st.title("Sign Up")
    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    if st.button("Register"):
        success, msg = create_user(name, email, password)
        if success:
            st.success(msg)
        else:
            st.error(msg)

# LOGIN
if menu == "Login":
    st.title("Login")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        success, token = authenticate_user(email, password)
        if success:
            st.session_state.token = token
            st.success("Logged in successfully")
        else:
            st.error("Invalid credentials")
# QUIZ (Protected)
if menu == "Quiz":
    if not st.session_state.token:
        st.warning("Please login first")
    else:
        st.title("FlashQuiz+")
        uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])
        if uploaded_file:
            text = extract_text(uploaded_file)

            # Generate quiz only once
            if "quiz" not in st.session_state:
                st.session_state.quiz = None
            if "answers" not in st.session_state:
                st.session_state.answers = {}

            if st.button("Generate Quiz"):
                st.session_state.answers = {}
                st.session_state.quiz = generate_ai_quiz(text) if USE_LLM else [q.dict() for q in generate_quiz(text)]

            if st.session_state.quiz:
                # Display all questions
                for i, q in enumerate(st.session_state.quiz):
                    st.subheader(f"Q{i+1}")
                    st.write(q["question"])
                    st.session_state.answers[i] = st.radio(
                        "Select an option",
                        q["options"],
                        key=f"q_{i}"
                    )

                # Single submit button for all questions
                if st.button("Submit Quiz"):
                    total = len(st.session_state.quiz)
                    correct = 0
                    wrong = 0
                    for i, q in enumerate(st.session_state.quiz):
                        if st.session_state.answers.get(i) == q["answer"]:
                            correct += 1
                        else:
                            wrong += 1
                    st.divider()
                    st.subheader("📊 Quiz Summary")
                    st.write(f"Total Questions: {total}")
                    st.write(f"Correct Answers: {correct}")
                    st.write(f"Wrong Answers: {wrong}")
