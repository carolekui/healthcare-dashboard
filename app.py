
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="Healthcare Dashboard",
    page_icon="🏥",
    layout="wide"
)


@st.cache_data
def create_data():
    np.random.seed(42)

    number_of_patients = 500

    data = pd.DataFrame({
        "PatientID": [
            f"P{str(i).zfill(4)}"
            for i in range(1, number_of_patients + 1)
        ],
        "Age": np.random.randint(1, 90, number_of_patients),
        "Gender": np.random.choice(
            ["Male", "Female"], number_of_patients
        ),
        "Condition": np.random.choice(
            ["Malaria", "Diabetes", "Hypertension", "Flu", "Other"],
            number_of_patients
        ),
        "Status": np.random.choice(
            ["Admitted", "Discharged", "Outpatient"],
            number_of_patients
        ),
        "AdmissionDate": pd.to_datetime("2026-01-01")
        + pd.to_timedelta(
            np.random.randint(0, 335, number_of_patients),
            unit="D"
        )
    })

    return data


df = create_data()

st.title("Healthcare Analytics Dashboard")
st.write("Monitor patient information and healthcare trends.")
st.caption("Demonstration project using synthetic patient data.")

# Dashboard filters
st.sidebar.header("Dashboard Filters")

selected_gender = st.sidebar.multiselect(
    "Select Gender",
    options=sorted(df["Gender"].unique()),
    default=sorted(df["Gender"].unique())
)

selected_condition = st.sidebar.multiselect(
    "Select Medical Condition",
    options=sorted(df["Condition"].unique()),
    default=sorted(df["Condition"].unique())
)

filtered_df = df[
    (df["Gender"].isin(selected_gender)) &
    (df["Condition"].isin(selected_condition))
]

# Key performance indicators
total_patients = len(filtered_df)

average_age = (
    filtered_df["Age"].mean()
    if total_patients > 0 else 0
)

admitted = len(
    filtered_df[filtered_df["Status"] == "Admitted"]
)

discharged = len(
    filtered_df[filtered_df["Status"] == "Discharged"]
)

st.subheader("Hospital Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Patients", total_patients)
col2.metric("Average Age", f"{average_age:.1f}")
col3.metric("Admitted Patients", admitted)
col4.metric("Discharged Patients", discharged)

# Patient analysis charts
st.subheader("Patient Analysis")

chart1, chart2 = st.columns(2)

with chart1:
    condition_counts = (
        filtered_df["Condition"]
        .value_counts()
        .reset_index()
    )

    condition_counts.columns = ["Condition", "Patients"]

    fig1 = px.bar(
        condition_counts,
        x="Condition",
        y="Patients",
        color="Condition",
        title="Patients by Medical Condition"
    )

    st.plotly_chart(fig1, use_container_width=True)

with chart2:
    gender_counts = (
        filtered_df["Gender"]
        .value_counts()
        .reset_index()
    )

    gender_counts.columns = ["Gender", "Patients"]

    fig2 = px.pie(
        gender_counts,
        names="Gender",
        values="Patients",
        hole=0.4,
        title="Patients by Gender"
    )

    st.plotly_chart(fig2, use_container_width=True)

# Age distribution
st.subheader("Patient Age Distribution")

fig3 = px.histogram(
    filtered_df,
    x="Age",
    nbins=15,
    title="Distribution of Patient Ages",
    labels={"Age": "Patient Age"}
)

st.plotly_chart(fig3, use_container_width=True)

# Patient records
st.subheader("Patient Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# Download filtered records
csv_data = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Patient Records",
    data=csv_data,
    file_name="healthcare_patient_records.csv",
    mime="text/csv"
)

st.caption("Healthcare Dashboard | Built with Python and Streamlit")
