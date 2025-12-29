import streamlit as st
import pandas as pd
import joblib

# Load models
reg_model = joblib.load("model_reg.pkl")
clf_model = joblib.load("model_clf.pkl")

st.set_page_config(page_title="AI Personal Study Mentor", layout="centered")

st.title("🎓 AI-Based Personal Study Mentor")
st.write("An intelligent mentor that adapts your study plan based on behavior and risk.")

st.header("📥 Enter Today's Study Details")

study_hours = st.slider("Study Hours", 0.5, 8.0, 2.0)
subject_difficulty = st.slider("Subject Difficulty (1 = Easy, 5 = Hard)", 1, 5, 3)
focus_level = st.slider("Focus Level (1–10)", 1, 10, 6)
sleep_hours = st.slider("Sleep Hours", 4.0, 9.0, 7.0)
stress_level = st.slider("Stress Level (1–10)", 1, 10, 4)
days_left = st.slider("Days Left for Exam", 1, 120, 30)
consistency_score = st.slider("Consistency Score (0–1)", 0.2, 1.0, 0.6)
distraction_level = st.slider("Distraction Level (1–10)", 1, 10, 4)

input_df = pd.DataFrame([[
    study_hours,
    subject_difficulty,
    focus_level,
    sleep_hours,
    stress_level,
    days_left,
    consistency_score,
    distraction_level
]], columns=[
    "study_hours",
    "subject_difficulty",
    "focus_level",
    "sleep_hours",
    "stress_level",
    "days_left",
    "consistency_score",
    "distraction_level"
])

if st.button("🔍 Analyze My Study Plan"):

    pred_score = reg_model.predict(input_df)[0]
    risk_pred = clf_model.predict(input_df)[0]

    risk_map = {0: "Low", 1: "Medium", 2: "High"}
    risk_level = risk_map[risk_pred]

    st.subheader("📊 AI Analysis")
    st.metric("Predicted Performance Score", f"{pred_score:.2f}")
    st.metric("Risk Level", risk_level)

    st.subheader("🧠 Mentor Recommendation")

    if risk_level == "High":
        st.warning("⚠️ High Risk Detected")
        st.write("• Study 30–45 minutes only")
        st.write("• Do light revision")
        st.write("• Sleep well and reduce stress")

    elif risk_level == "Medium":
        st.info("⚖️ Moderate Risk")
        st.write("• Study 1–2 hours")
        st.write("• Revise weak topics")
        st.write("• Avoid multitasking")

    else:
        st.success("✅ Low Risk – You're on Track")
        if pred_score < 60:
            st.write("• Focus on fundamentals")
            st.write("• Study 2–3 hours")
        else:
            st.write("• You can push slightly")
            st.write("• Study 3–4 hours")
