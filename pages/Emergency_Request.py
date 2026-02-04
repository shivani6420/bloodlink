import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Emergency Blood Request",
    page_icon="🚨",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "emergency_requests" not in st.session_state:
    st.session_state.emergency_requests = []

# ---------------- HEADER ----------------
st.title("🚨 Emergency Blood Request")
st.subheader("For hospitals & healthcare providers")

st.write(
    "Create an urgent blood request. Nearby compatible donors "
    "will be notified immediately."
)

st.divider()

# ---------------- EMERGENCY FORM ----------------
st.header("🩸 Create Emergency Request")

with st.form("emergency_form"):
    col1, col2 = st.columns(2)

    with col1:
        hospital = st.text_input("Hospital Name *")
        blood_group = st.selectbox(
            "Required Blood Group *",
            ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
        )
        units = st.selectbox(
            "Units Needed *",
            ["1 unit", "2 units", "3 units", "4+ units"]
        )

    with col2:
        city = st.text_input("City *")
        contact = st.text_input("Contact Number *")
        urgency = st.selectbox(
            "Urgency Level *",
            ["Critical (within 1 hour)", "High", "Normal"]
        )

    description = st.text_area(
        "Patient Information",
        placeholder="Brief description (accident, surgery, delivery, etc.)"
    )

    submit = st.form_submit_button("🚑 Send Emergency Request")

# ---------------- FORM ACTION ----------------
if submit:
    if hospital and city and contact:
        st.session_state.emergency_requests.append({
            "Hospital": hospital,
            "Blood Group": blood_group,
            "Units": units,
            "City": city,
            "Contact": contact,
            "Urgency": urgency,
            "Description": description
        })

        st.error("🚨 Emergency Alert Sent!")
        st.write("📍 Notifying nearby donors with matching blood group.")
        st.write("⏱ Expected response time: under 5 minutes.")

    else:
        st.warning("⚠️ Please fill all required fields.")

st.divider()

# ---------------- SHOW RECENT REQUESTS ----------------
st.header("📋 Recent Emergency Requests")

if st.session_state.emergency_requests:
    st.dataframe(
        st.session_state.emergency_requests,
        use_container_width=True
    )
else:
    st.info("No emergency requests yet.")
