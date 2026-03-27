import streamlit as st
import requests

st.title("Leave Management System")

employee_id = st.text_input("Employee ID")
start_date = st.date_input("Start Date")
end_date = st.date_input("End Date")
leave_type = st.selectbox("Leave Type", ["Vacation", "Sick"])
reason = st.text_area("Reason")

if st.button("Submit Leave Request"):
    payload = {
        "employee_id": employee_id,
        "start_date": str(start_date),
        "end_date": str(end_date),
        "leave_type": leave_type,
        "reason": reason
    }

    response = requests.post("http://localhost:5000/leave_requests", json=payload)

    if response.status_code == 200:
        st.success("Leave request submitted successfully")
    else:
        st.error(response.json()["message"])