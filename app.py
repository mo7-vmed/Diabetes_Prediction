
import streamlit as st
st.set_page_config(
    page_title="Diabetes Prediction",
    page_icon="🩺",
    layout="wide"
)
st.sidebar.title("🩺 Diabetes Prediction")
st.sidebar.markdown("---")
st.title("🩺 Diabetes Prediction System")
st.markdown("""
### Welcome to Diabetes Prediction System

An interactive Machine Learning application designed to
analyze diabetes-related data and predict diabetes risk
based on different health and lifestyle features.
""")
st.info(
    "This application is developed for educational purposes "
    "and is not a substitute for professional medical advice."
)
st.markdown("---")
st.header("📌 Project Overview")
st.write("""
The main goal of this project is to explore health-related
factors associated with diabetes and build a Machine Learning
model capable of predicting diabetes based on patient data.

The application provides two main sections:
Data Analysis and Diabetes Prediction.
""")
st.markdown("---")
st.header("🚀 Explore Our Application")
st.write("Choose one of the following sections to get started.")
col1, col2 = st.columns(2)
with col1:
    with st.container(border=True, height=280):
        st.subheader("📊 Diabetes Dashboard")
        st.write("""
        Explore and analyze the diabetes dataset through
        interactive charts, statistics, and visualizations.

        Discover patterns and relationships between
        health features and diabetes.
        """)
        st.button(
            "Go to Dashboard →",
            key="dashboard_btn",
            use_container_width=True,
            on_click=st.switch_page,
            args=("pages/1_Dashboard.py",)
        )
with col2:
    with st.container(border=True, height=280):
        st.subheader("🤖 Diabetes Prediction")
        st.write("""
        Enter patient health information and use our
        trained Machine Learning model to predict
        whether the patient is diabetic or non-diabetic.
        """)
        st.button(
            "Go to Prediction →",
            key="prediction_btn",
            use_container_width=True,
            on_click=st.switch_page,
            args=("pages/2_Prediction.py",)
        )
st.markdown("---")
st.header("⚙️ How It Works")
col1, col2, col3 = st.columns(3)
with col1:
    st.subheader("1. Data Analysis")
    st.write("""
    Explore the dataset and analyze
    important features using interactive
    charts and statistics.
    """)
with col2:
    st.subheader("2. Data Processing")
    st.write("""
    Patient information is processed
    using the same preprocessing steps
    applied during model training.
    """)
with col3:
    st.subheader("3. Prediction")
    st.write("""
    The trained Machine Learning model
    analyzes the input and generates
    a prediction.
    """)
st.markdown("---")
st.header("✨ Key Features")
st.markdown("""
- Interactive data visualization.
- Patient information filtering.
- Statistical analysis of diabetes-related features.
- Machine Learning-based prediction.
- User-friendly interface.
- Downloadable filtered dataset.
""")
st.markdown("---")
st.header("📁 Dataset Information")
st.write("""
The project uses a diabetes prediction dataset containing
health and lifestyle information, including:
""")
st.markdown("""
- Gender
- Age
- Hypertension
- Heart Disease
- Smoking History
- BMI
- HbA1c Level
- Blood Glucose Level
""")
st.markdown("---")
st.caption(
    "Diabetes Prediction Using Machine Learning | "
    "Educational Graduation Project"
)
