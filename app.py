import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="BloodLink",
    page_icon="🩸",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "donors" not in st.session_state:
    st.session_state.donors = []

# ---------------- HEADER ----------------
st.title("🩸 BloodLink")
st.subheader("Every Drop Counts. Every Second Matters.")
st.write(
    "A smart emergency blood donation network connecting verified donors "
    "with hospitals in real time."
)
st.divider()

# ---------------- NAVIGATION ----------------
menu = st.radio(
    "Navigate",
    ["Home", "Register as Donor", "Emergency Request", "Find Donors"],
    horizontal=True
)

# ================= HOME =================
if menu == "Home":
    col1, col2, col3 = st.columns(3)
    col1.metric("Verified Donors", "1,247")
    col2.metric("Avg Response Time", "< 5 min")
    col3.metric("Lives Saved", "3,741")
    st.success("🚑 Real-time donor matching saves lives during emergencies.")

# ================= REGISTER DONOR =================
elif menu == "Register as Donor":
    st.header("🧑‍⚕️ Register as a Blood Donor")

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
        if name and phone and city:
            st.session_state.donors.append({
                "Name": name,
                "Blood Group": blood,
                "City": city,
                "Phone": phone
            })
            st.success("✅ Donor registered successfully!")
        else:
            st.warning("⚠️ Please fill all details.")

# ================= EMERGENCY REQUEST =================
elif menu == "Emergency Request":
    st.header("🚨 Emergency Blood Request")
    st.write(
        "Raise an urgent blood request. Nearby verified donors "
        "will be notified immediately."
    )
    st.divider()

    with st.form("emergency_request_form"):
        col1, col2 = st.columns(2)

        with col1:
            req_blood = st.selectbox(
                "Required Blood Group",
                ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
            )
            hospital = st.text_input("Hospital Name")

        with col2:
            city = st.text_input("City")
            contact = st.text_input("Contact Number")

        urgency = st.selectbox(
            "Urgency Level",
            ["Critical (within 1 hour)", "High", "Normal"]
        )

        submit_req = st.form_submit_button("🚑 Send Emergency Request")

    if submit_req:
        if hospital and city and contact:
            st.error("🚨 Emergency Alert Sent!")
            st.write("📍 Notifying nearby donors with matching blood group.")
            st.write("⏱ Expected response time: under 5 minutes.")
        else:
            st.warning("⚠️ Please fill all required fields.")

# ================= FIND DONORS =================
elif menu == "Find Donors":
    st.header("🔍 Find Nearby Blood Donors")
    st.write(
        "Hospitals and patients can search for verified donors "
        "based on blood group and city."
    )
    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        filter_blood = st.selectbox(
            "Blood Group",
            ["All", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
        )

    with col2:
        filter_city = st.text_input("City")

    if st.session_state.donors:
        df = pd.DataFrame(st.session_state.donors)

        if filter_blood != "All":
            df = df[df["Blood Group"] == filter_blood]

        if filter_city:
            df = df[df["City"].str.contains(filter_city, case=False)]

        st.dataframe(df, use_container_width=True)
    else:
        st.info("No donors registered yet.")
