import streamlit as st

from model import predict_marks

st.set_page_config(
    page_title="Student Marks Prediction",
    layout="wide"
)

st.title("Student Marks Prediction System")
st.write("Predict student examination marks using Machine Learning.")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Machine Learning Model", "Linear Regression")

with col2:
    st.metric("Prediction Type", "Marks Prediction")

with col3:
    st.metric("Technology", "Python")

st.divider()

st.subheader("Predict Student Marks")

with st.form("prediction_form"):

    student_name = st.text_input("Student Name")

    study_hours = st.number_input(
        "Study Hours Per Day",
        min_value=0.0,
        max_value=10.0,
        value=2.0,
        step=0.5
    )

    submit = st.form_submit_button("Predict Marks")

    if submit:

        if student_name.strip() == "":
            st.warning("Please enter student name.")

        else:
            result = predict_marks(study_hours)

            st.success("Prediction Completed!")

            st.subheader("Prediction Result")

            st.metric(
                "Predicted Marks",
                f"{result} / 100"
            )

            st.progress(int(result))

            if result >= 80:
                st.success("Excellent Performance!")

            elif result >= 60:
                st.info("Good Performance!")

            elif result >= 40:
                st.warning("Average Performance!")

            else:
                st.error("Needs Improvement!")

            st.write("Student Name:", student_name)
            st.write("Study Hours:", study_hours)

st.caption("Student Marks Prediction System | Machine Learning Project")