import streamlit as st

st.title("🧑‍⚕️ Register as a Blood Donor")

if "donors" not in st.session_state:
    st.session_state.donors = []

with st.form("donor_form"):
    name = st.text_input("Full Name")
    blood = st.selectbox(
        "Blood Group",
        ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    )
    city = st.text_input("City")
    phone = st.text_input("Phone Number")
    submit = st.form_submit_button("Register")

if submit:
    if name and city and phone:
        st.session_state.donors.append({
            "Name": name,
            "Blood Group": blood,
            "City": city,
            "Phone": phone
        })
        st.success("✅ Donor registered successfully!")
    else:
        st.warning("⚠️ Please fill all details.")
