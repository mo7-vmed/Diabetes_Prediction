
import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(
    page_title="Diabetes Dashboard",
    page_icon="📊",
    layout="wide"
)
@st.cache_data
def load_data():
    return pd.read_csv("diabetes_cleaned.csv")
df = load_data()
st.sidebar.title("📊 Dashboard")
st.sidebar.markdown("---")
st.title("Diabetes Analytics Dashboard")
st.caption("Explore the dataset and analyze diabetes-related patterns.")
st.sidebar.subheader("Filters")
gender_options = ["All"] + sorted(df["gender"].dropna().unique().tolist())
selected_gender = st.sidebar.selectbox(
    "Gender",
    gender_options
)
min_age = int(df["age"].min())
max_age = int(df["age"].max())
age_range = st.sidebar.slider(
    "Age Range",
    min_value=min_age,
    max_value=max_age,
    value=(min_age, max_age)
)
filtered_df = df.copy()
if selected_gender != "All":
    filtered_df = filtered_df[
        filtered_df["gender"] == selected_gender
    ]
filtered_df = filtered_df[
    (filtered_df["age"] >= age_range[0]) &
    (filtered_df["age"] <= age_range[1])
]
filtered_df["diabetes_label"] = filtered_df["diabetes"].map({
    0: "Non-Diabetic",
    1: "Diabetic"
})
st.subheader("General Statistics")
total = len(filtered_df)
diabetic = int((filtered_df["diabetes"] == 1).sum())
non_diabetic = int((filtered_df["diabetes"] == 0).sum())
diabetes_percentage = (
    diabetic / total * 100 if total > 0 else 0
)
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Patients", f"{total:,}")
col2.metric("Diabetic Patients", f"{diabetic:,}")
col3.metric("Non-Diabetic Patients", f"{non_diabetic:,}")
col4.metric("Diabetes Percentage", f"{diabetes_percentage:.2f}%")
st.markdown("---")
if filtered_df.empty:
    st.warning("No data available for the selected filters.")
else:
    st.subheader("Diabetes Distribution")
    diabetes_counts = (
        filtered_df["diabetes_label"]
        .value_counts()
        .reset_index()
    )
    diabetes_counts.columns = ["Status", "Count"]
    fig = px.pie(
        diabetes_counts,
        names="Status",
        values="Count",
        hole=0.5,
        title="Diabetic vs Non-Diabetic Patients"
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    st.subheader("Age Analysis")
    col1, col2 = st.columns(2)
    with col1:
        fig = px.histogram(
            filtered_df,
            x="age",
            color="diabetes_label",
            barmode="overlay",
            opacity=0.7,
            nbins=30,
            title="Age Distribution by Diabetes"
        )
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig = px.box(
            filtered_df,
            x="diabetes_label",
            y="age",
            color="diabetes_label",
            title="Age vs Diabetes"
        )
        st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    st.subheader("BMI Analysis")
    col1, col2 = st.columns(2)
    with col1:
        fig = px.histogram(
            filtered_df,
            x="bmi",
            color="diabetes_label",
            barmode="overlay",
            opacity=0.7,
            title="BMI Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig = px.box(
            filtered_df,
            x="diabetes_label",
            y="bmi",
            color="diabetes_label",
            title="BMI vs Diabetes"
        )
        st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    st.subheader("HbA1c Level Analysis")
    fig = px.histogram(
        filtered_df,
        x="HbA1c_level",
        color="diabetes_label",
        barmode="overlay",
        opacity=0.7,
        title="HbA1c Level Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("Blood Glucose Analysis")
    fig = px.histogram(
        filtered_df,
        x="blood_glucose_level",
        color="diabetes_label",
        barmode="overlay",
        opacity=0.7,
        title="Blood Glucose Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    st.subheader("Gender Analysis")
    gender_data = (
        filtered_df.groupby(["gender", "diabetes_label"])
        .size()
        .reset_index(name="Count")
    )
    fig = px.bar(
        gender_data,
        x="gender",
        y="Count",
        color="diabetes_label",
        barmode="group",
        title="Diabetes Distribution by Gender"
    )
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("Smoking History Analysis")
    smoking_data = (
        filtered_df.groupby(["smoking_history", "diabetes_label"])
        .size()
        .reset_index(name="Count")
    )
    fig = px.bar(
        smoking_data,
        x="smoking_history",
        y="Count",
        color="diabetes_label",
        barmode="group",
        title="Smoking History vs Diabetes"
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    st.subheader("Correlation Heatmap")
    numeric_df = filtered_df.drop(
        columns=["diabetes_label"]
    ).select_dtypes(include="number")
    corr = numeric_df.corr()
    fig = px.imshow(
        corr,
        text_auto=".2f",
        aspect="auto",
        color_continuous_scale="RdBu_r",
        title="Feature Correlation Matrix"
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    st.subheader("Dataset Preview")
    st.dataframe(
        filtered_df.drop(columns=["diabetes_label"]).head(100),
        use_container_width=True
    )
    csv = filtered_df.drop(
        columns=["diabetes_label"]
    ).to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Filtered Dataset",
        data=csv,
        file_name="filtered_diabetes_data.csv",
        mime="text/csv"
    )
