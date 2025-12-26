import os
import sys
import streamlit as st

# ---------- PATH SETUP ----------
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# ---------- IMPORTS ----------
from backend.auth.auth_utils import create_user, authenticate_user
from services.document_loader import extract_text
from services.quiz_generator import generate_fallback_mcqs
from services.llm_quiz_generator import generate_ai_quiz
from utils.analytics import calculate_stats
from backend.config import USE_LLM

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Flash-Doc2Quiz", layout="centered")

# ---------- SESSION STATE ----------
st.session_state.setdefault("token", None)
st.session_state.setdefault("quiz", [])
st.session_state.setdefault("user_answers", {})
st.session_state.setdefault("page", "signup")  # signup | login | quiz

# ================== SIGNUP ==================
if st.session_state.page == "signup":
    st.title("📝 Sign Up")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register"):
        success, msg = create_user(name, email, password)
        if success:
            st.success(msg)
            st.session_state.page = "login"
            st.rerun()  # 🔥 IMPORTANT: instant redirect
        else:
            st.error(msg)

# ================== LOGIN ==================
elif st.session_state.page == "login":
    st.title("🔐 Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        success, token = authenticate_user(email, password)
        if success:
            st.session_state.token = token
            st.session_state.page = "quiz"
            st.success("Logged in successfully")
            st.rerun()  # 🔥 redirect to quiz
        else:
            st.error("Invalid credentials")

# ================== QUIZ ==================
elif st.session_state.page == "quiz":
    if not st.session_state.token:
        st.session_state.page = "login"
        st.rerun()

    st.title("📄 Flash-Doc2Quiz")

    uploaded_file = st.file_uploader("Upload a PDF document", type=["pdf"])

    quiz_type = st.radio(
        "Select Question Type",
        ["Multiple Choice (MCQs)", "Question & Answer"]
    )

    if uploaded_file and st.button("🚀 Generate Quiz"):
        text = extract_text(uploaded_file)
        st.session_state.user_answers = {}
        st.session_state.quiz = []

        if USE_LLM:
            try:
                st.session_state.quiz = generate_ai_quiz(
                    text,
                    mode="mcq" if "MCQ" in quiz_type else "qa"
                )
            except Exception:
                st.warning("AI failed. Using fallback generator.")
                st.session_state.quiz = generate_fallback_mcqs(text)
        else:
            st.session_state.quiz = generate_fallback_mcqs(text)

    # ---------- DISPLAY QUIZ ----------
    if st.session_state.quiz:
        st.divider()
        st.subheader("🧠 Quiz")

        for idx, q in enumerate(st.session_state.quiz):
            question = q.question
            q_type = q.type
            options = q.options
            answer = q.answer

            st.markdown(f"**Q{idx+1}. {question}**")

            # ---------- MCQs (NO PRE-SELECTION) ----------
            if q_type == "mcq":
                st.session_state.user_answers.setdefault(idx, "")

                options_with_placeholder = [""] + options

                selected = st.radio(
                    label="",
                    options=options_with_placeholder,
                    key=f"mcq_{idx}",
                    format_func=lambda x: "Select an option" if x == "" else x
                )

                st.session_state.user_answers[idx] = selected

            # ---------- QA ----------
            else:
                st.session_state.user_answers[idx] = st.text_input(
                    "Your Answer",
                    key=f"qa_{idx}"
                )

        # ---------- SUBMIT ----------
        if st.button("✅ Submit Quiz"):
            results = []

            for idx, q in enumerate(st.session_state.quiz):
                user_ans = st.session_state.user_answers.get(idx, "")
                correct = q.answer

                is_correct = (
                    str(user_ans).strip().lower()
                    == str(correct).strip().lower()
                )

                results.append({"is_correct": is_correct})

            total, correct_count, wrong_count = calculate_stats(results)

            st.divider()
            st.subheader("📊 Quiz Summary")
            st.write(f"**Total Questions:** {total}")
            st.write(f"✅ **Correct:** {correct_count}")
            st.write(f"❌ **Wrong:** {wrong_count}")
