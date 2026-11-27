import streamlit as st
from datetime import date

st.set_page_config(page_title="Study Planner", page_icon="📚")

st.title("📚 My Study Planner")
st.write("Plan your study time smartly!")

name = st.text_input("Enter your name")
hours = st.number_input("Daily study hours", 1, 12, 2)

st.subheader("Add your subjects")

count = st.number_input("Number of subjects", 1, 5, 3)

subjects = []

for i in range(int(count)):
    subject = st.text_input(f"Subject {i+1}", key=f"s{i}")
    difficulty = st.slider(
        f"Difficulty of Subject {i+1}",
        1, 5, 3, key=f"d{i}"
    )
    exam = st.date_input(
        f"Exam date for Subject {i+1}",
        value=date.today(),
        key=f"e{i}"
    )

    if subject:
        subjects.append({
            "name": subject,
            "difficulty": difficulty,
            "exam": exam
        })

if st.button("Generate My Study Plan"):

    if not name:
        st.warning("Please enter your name.")

    elif not subjects:
        st.warning("Please add subjects.")

    else:
        st.success(f"Hello {name}! Your plan is ready.")

        today = date.today()

        for s in subjects:
            days = max((s["exam"] - today).days, 1)
            s["priority"] = s["difficulty"] / days

        subjects.sort(
            key=lambda x: x["priority"],
            reverse=True
        )

        total_minutes = int(hours * 60)
        each_time = total_minutes // len(subjects)

        st.header("Your Daily Timetable")

        for s in subjects:
            st.write(f"### 📖 {s['name']}")
            st.write(f"Study time: {each_time} minutes")
            st.write(f"Difficulty: {s['difficulty']}/5")
            st.write(f"Priority: {round(s['priority'], 2)}")
            st.write("---")

        st.info("Start with the subject having the highest priority!")
