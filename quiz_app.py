import streamlit as st
import random

st.title("QuizBuddy - Fresh AI Quiz App")
st.write("Test your knowledge and challenge yourself!")

# Questions
questions = [
    {"question": "Which planet is known as the Red Planet?", "options": ["Mars", "Venus", "Jupiter"], "answer": "Mars"},
    {"question": "H2O is the chemical formula for?", "options": ["Water", "Oxygen", "Hydrogen"], "answer": "Water"},
    {"question": "The largest mammal is?", "options": ["Elephant", "Blue Whale", "Giraffe"], "answer": "Blue Whale"},
    {"question": "How many continents are there?", "options": ["5", "6", "7"], "answer": "7"},
    {"question": "The fastest land animal is?", "options": ["Cheetah", "Lion", "Tiger"], "answer": "Cheetah"}
]

# Shuffle questions to make each attempt unique
random.shuffle(questions)

# Initialize session state for user answers
if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}

# Display questions
for idx, q in enumerate(questions):
    st.subheader(f"Q{idx+1}: {q['question']}")
    # Use session state to store the selected option
    selected_option = st.radio(
        "Choose an answer:",
        q["options"],
        key=f"q{idx}"
    )
    st.session_state.user_answers[q["question"]] = selected_option

# Submit button
if st.button("Submit Quiz"):
    score = 0
    for q in questions:
        if st.session_state.user_answers.get(q["question"]) == q["answer"]:
            score += 1

    st.success(f"Your total score: {score} / {len(questions)}")

    # Feedback
    if score == len(questions):
        st.balloons()
        st.write("Perfect score! 🎉")
    elif score >= len(questions)//2:
        st.write("Good job! Keep practicing!")
    else:
        st.write("Don't worry, try again to improve!")
