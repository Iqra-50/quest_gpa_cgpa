import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="QUEST GPA & CGPA Calculator", layout="wide")
st.title("🎓 QUEST University GPA & CGPA Prediction System")

# -----------------------------
# Sidebar Menu
# -----------------------------
menu = st.sidebar.selectbox(
    "Select Option",
    ["Semester GPA Calculator", "Final CGPA Calculator"]
)

# -----------------------------
# QUEST Grade Function (Official)
# -----------------------------
def quest_grade_point(percentage):
    if percentage >= 90:
        return 4.0
    elif percentage >= 81:
        return 3.5
    elif percentage >= 73:
        return 3.0
    elif percentage >= 65:
        return 2.5
    elif percentage >= 60:
        return 2.0
    elif percentage >= 55:
        return 1.5
    elif percentage >= 50:
        return 1.0
    else:
        return 0.0

# =================================
# Semester GPA Calculator
# =================================
if menu == "Semester GPA Calculator":
    st.header("📘 Semester GPA Calculator (Per Semester)")

    subjects = st.number_input("Number of Subjects (including labs if any)", min_value=3, max_value=16, value=5)

    all_marks = []
    all_credits = []
    all_percentages = []

    for i in range(subjects):
        st.subheader(f"Subject {i+1}")
        sub_type = st.selectbox(f"Type (Major/Minor)", ["Major", "Minor"], key=f"type{i}")
        credit = st.number_input("Credit Hours", 1, 4, key=f"credit{i}")
        theory_marks = st.number_input("Theory Marks Obtained", 0, 100, key=f"theory{i}")
        practical_marks = st.number_input("Practical Marks Obtained", 0, 100, key=f"practical{i}")
        # Internal/Assignment/Performance marks weight
        if sub_type=="Major":
            internal_weight = 20
            exam_weight = 80
        else:
            internal_weight = 10
            exam_weight = 40
        internal_marks = st.number_input(f"Internal / Assignment / Performance Marks", 0, internal_weight, key=f"internal{i}")

        # Total Marks Calculation
        total_obtained = (theory_marks * exam_weight/100) + (practical_marks * exam_weight/100) + internal_marks
        max_total = exam_weight + internal_weight
        percentage = (total_obtained / max_total) * 100
        all_percentages.append(round(percentage,2))
        grade_point = quest_grade_point(percentage)
        all_marks.append(grade_point)
        all_credits.append(credit)

    if st.button("Calculate Semester GPA"):
        total_quality_points = sum(g * c for g, c in zip(all_marks, all_credits))
        total_credits = sum(all_credits)
        gpa = total_quality_points / total_credits
        st.subheader("🎯 Semester GPA")
        st.success(round(gpa,2))
        st.info(f"Total Credits: {total_credits}")

        if gpa >= 2.0:
            st.success("✅ PASS")
        else:
            st.error("❌ FAIL")

        # Graph Actual vs Scaled Percentage
        fig, ax = plt.subplots(figsize=(10,5))
        x = np.arange(1, subjects+1)
        ax.bar(x-0.15, all_marks, width=0.3, color='skyblue', label='Calculated GPA')
        ax.bar(x+0.15, np.array(all_percentages)/25, width=0.3, color='orange', label='Scaled % to GPA')
        ax.set_xticks(x)
        ax.set_xticklabels([f"Sub{i}" for i in range(1, subjects+1)])
        ax.set_ylim(0,4.5)
        ax.set_xlabel("Subjects")
        ax.set_ylabel("GPA / Scaled")
        ax.set_title("Actual GPA vs Scaled Percentage")
        ax.legend()
        st.pyplot(fig)

# =================================
# Final CGPA Calculator
# =================================
if menu == "Final CGPA Calculator":
    st.header("📙 Final CGPA Calculator (Overall Program)")

    total_semesters = st.number_input("Total Number of Semesters (1-8)", min_value=1, max_value=8, value=8)
    sem_gpa = []

    for i in range(total_semesters):
        g = st.number_input(f"Semester {i+1} GPA (0.0-4.0)", 0.0, 4.0, 3.0, key=f"cgpa_sem{i}")
        sem_gpa.append(g)

    if st.button("Calculate Final CGPA"):
        final_cgpa = sum(sem_gpa)/len(sem_gpa)
        st.subheader("🎯 Final CGPA")
        st.success(round(final_cgpa,2))

        if final_cgpa >= 2.0:
            st.success("✅ PASS")
        else:
            st.error("❌ FAIL")

        # Graph Semester Trend
        fig, ax = plt.subplots(figsize=(10,5))
        ax.plot(range(1,total_semesters+1), sem_gpa, marker='o', linestyle='-', color='purple', label='Semester GPA')
        ax.hlines(final_cgpa, 1, total_semesters, colors='green', linestyles='dashed', label='Final CGPA')
        ax.set_xticks(range(1,total_semesters+1))
        ax.set_xlabel("Semester")
        ax.set_ylabel("GPA / CGPA")
        ax.set_title("Semester GPA Trend & Final CGPA")
        ax.legend()
        st.pyplot(fig)