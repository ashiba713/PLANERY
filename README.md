# PLANERY
AI-Based Personal Study Mentor
An intelligent, behavior-aware study guidance system that predicts academic performance, detects study risk, and provides adaptive study recommendations using Machine Learning.

Problem Statement

Students often study hard but inefficiently due to:

Lack of personalized guidance

Ignoring factors like focus, stress, sleep, and consistency

No early warning for burnout or academic risk

Existing planners and reminder apps are static and do not adapt to real student behavior.

Solution Overview

The AI-Based Personal Study Mentor acts like a virtual academic mentor by:

Analyzing daily study behavior

Predicting performance outcomes

Detecting risk levels (Low / Medium / High)

Recommending adaptive study strategies

This system focuses on decision intelligence, not just scheduling.

Key Features

Performance Prediction using behavioral features

Risk Detection for burnout and backlog

Rule-based Recommendation Engine

Interactive Streamlit Web App

Explainable ML with Feature Importance

System Architecture
User Input
   ↓
Feature Engineering
   ↓
ML Models
   ↓
Risk & Performance Prediction
   ↓
Decision Engine
   ↓
Personalized Study Recommendation

Project Structure
personal_study_mentor/
│
├── app.py                      # Streamlit application
├── study_mentor_dataset.csv    # Synthetic behavioral dataset
├── model_reg.pkl               # Performance prediction model
├── model_clf.pkl               # Risk classification model
├── requirements.txt            # Dependencies
└── README.md                   # Project documentation

Dataset Description

Type: Synthetic, behaviorally-informed

Size: 1000 samples

Purpose: Simulate realistic student learning behavior

Input Features

Study hours

Subject difficulty

Focus level

Sleep hours

Stress level

Days left for exam

Consistency score

Distraction level

Output Labels

performance_score (Regression)

risk_level (Classification)

Machine Learning Models
Task	Model Used
Performance Prediction	Random Forest Regressor
Risk Classification	Random Forest Classifier

Why Random Forest?

Handles non-linear relationships

Robust to noise

Provides feature importance

Highly interpretable

Model Evaluation

Regression

MAE: ~4–7

RMSE: ~6–9

Classification

Accuracy: ~85–90%

Key insight:

Focus and consistency have higher impact than raw study hours.

Recommendation Logic

The system converts predictions into actions:

High Risk

Light revision only

Reduced study time

Emphasis on sleep and stress reduction

Medium Risk

Moderate study load

Weak topic revision

Low Risk

New topic learning + revision

Increased study duration if performance is strong

Application Demo

Built using Streamlit, the app allows users to:

Enter daily study details

View predicted performance

See detected risk level

Receive mentor-style study advice

Tech Stack

Python

Pandas, NumPy

Scikit-learn

Streamlit

Joblib

Matplotlib

▶️ How to Run the Project
1️⃣ Clone the repository
git clone https://github.com/your-username/ai-personal-study-mentor.git
cd ai-personal-study-mentor

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run the application
streamlit run app.py

Future Enhancements

Chatbot-based mentor interface

Mobile application

Real student data integration

Institutional dashboards

Wearable-based fatigue tracking

Conclusion

This project demonstrates how AI can guide smarter learning decisions by understanding student behavior rather than enforcing rigid schedules.
It bridges the gap between prediction and actionable mentorship.

Author

Ashiba Alben A
B.Tech – Artificial Intelligence & Data Science
