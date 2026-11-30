
import streamlit as st
import pandas as pd
import joblib
st.set_page_config(
    page_title="Diabetes Prediction",
    page_icon="🩺",
    layout="wide"
)
st.title("Diabetes Prediction")
st.caption("Enter patient information to predict diabetes.")
@st.cache_resource
def load_files():
    model = joblib.load("model.pkl")
    lb = joblib.load("gender_encoder.pkl")
    ohe = joblib.load("smoking_history_encoder.pkl")
    scaler = joblib.load("scaler.pkl")
    features = joblib.load("features.pkl")
    return model, lb, ohe, scaler, features
st.subheader("Patient Information")
with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    with col1:
        gender = st.selectbox(
            "Gender",
            ["Female", "Male"]
        )
        age = st.number_input(
            "Age",
            min_value=0,
            max_value=100,
            value=30
        )
        hypertension = st.selectbox(
            "Hypertension",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )
        heart_disease = st.selectbox(
            "Heart Disease",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )
    with col2:
        smoking_history = st.selectbox(
            "Smoking History",
            ["current", "ever", "former", "never", "not current"]
        )
        bmi = st.number_input(
            "BMI",
            min_value=10.0,
            max_value=100.0,
            value=25.0,
            step=0.1
        )
        hba1c = st.number_input(
            "HbA1c Level",
            min_value=3.0,
            max_value=15.0,
            value=5.5,
            step=0.1
        )
        glucose = st.number_input(
            "Blood Glucose Level",
            min_value=50,
            max_value=400,
            value=100
        )
    submitted = st.form_submit_button(
        "Predict",
        use_container_width=True
    )
if submitted:
    try:
        model, lb, ohe, scaler, features = load_files()
        input_df = pd.DataFrame([{
            "gender": gender,
            "age": age,
            "hypertension": hypertension,
            "heart_disease": heart_disease,
            "smoking_history": smoking_history,
            "bmi": bmi,
            "HbA1c_level": hba1c,
            "blood_glucose_level": glucose
        }])
        input_df["gender"] = lb.transform(
            input_df["gender"]
        )
        encoded = ohe.transform(
        input_df[["smoking_history"]]
)
        encoded_df = pd.DataFrame(
    encoded.toarray(),
    columns=ohe.get_feature_names_out(["smoking_history"]),
    index=input_df.index
    )
        input_df = pd.concat(
            [input_df.drop("smoking_history", axis=1), encoded_df],
            axis=1
        )
        input_df = input_df[features]
        input_scaled = scaler.transform(input_df)
        prediction = model.predict(input_scaled)[0]
        st.markdown("---")
        st.subheader("Prediction Result")
        if prediction == 1:
            st.error("The model predicts: Diabetic")
        else:
            st.success("The model predicts: Non-Diabetic")
        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(input_scaled)[0]
            st.write(
                f"Non-Diabetic Probability: {probabilities[0] * 100:.2f}%"
            )
            st.write(
                f"Diabetic Probability: {probabilities[1] * 100:.2f}%"
            )
            st.progress(float(probabilities[1]))
        st.warning(
            "This prediction is for educational purposes only "
            "and is not a medical diagnosis."
        )
    except FileNotFoundError as e:
        st.error(f"Missing model file: {e.filename}")
    except Exception as e:
        st.error(f"Prediction Error: {e}")
