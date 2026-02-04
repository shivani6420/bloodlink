import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Find Blood Donors",
    page_icon="🔍",
    layout="wide"
)

# ---------------- SESSION STATE (SAFE INIT) ----------------
if "donors" not in st.session_state:
    st.session_state.donors = [
        {"Name": "Shivani", "Blood Group": "B+", "City": "Bangalore", "Area": "HSR Layout", "Donations": 15, "Available": "Yes"},
        {"Name": "Rahul Sharma", "Blood Group": "O+", "City": "Bangalore", "Area": "Koramangala", "Donations": 12, "Available": "Yes"},
        {"Name": "Meera Iyer", "Blood Group": "O+", "City": "Bangalore", "Area": "BTM Layout", "Donations": 10, "Available": "Yes"},
        {"Name": "Priya Patel", "Blood Group": "A+", "City": "Bangalore", "Area": "Indiranagar", "Donations": 8, "Available": "Yes"},
        {"Name": "Karthik Nair", "Blood Group": "B-", "City": "Bangalore", "Area": "Marathahalli", "Donations": 7, "Available": "Yes"},
        {"Name": "Sneha Reddy", "Blood Group": "O-", "City": "Bangalore", "Area": "Whitefield", "Donations": 5, "Available": "Yes"},
        {"Name": "Ananya Gupta", "Blood Group": "A-", "City": "Bangalore", "Area": "Jayanagar", "Donations": 3, "Available": "No"},
        {"Name": "Vikram Singh", "Blood Group": "AB+", "City": "Bangalore", "Area": "Electronic City", "Donations": 0, "Available": "Yes"},
    ]

# ---------------- HEADER ----------------
st.title("🔍 Find Blood Donors")
st.subheader("Search our network of verified donors by blood group and location")
st.divider()

# ---------------- FILTERS ----------------
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    search = st.text_input("Search by name / city / area")

with col2:
    blood_filter = st.selectbox(
        "Blood Group",
        ["All", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    )

with col3:
    availability = st.selectbox(
        "Availability",
        ["All", "Yes", "No"]
    )

# ---------------- DATA ----------------
df = pd.DataFrame(st.session_state.donors)

# ---------------- FILTER LOGIC (SAFE) ----------------
if search:
    df = df[
        df["Name"].str.contains(search, case=False, na=False)
        | df["City"].str.contains(search, case=False, na=False)
        | df["Area"].str.contains(search, case=False, na=False)
    ]

if blood_filter != "All":
    df = df[df["Blood Group"] == blood_filter]

if availability != "All":
    df = df[df["Available"] == availability]

st.markdown(f"### Showing {len(df)} donors")

# ---------------- DONOR CARDS ----------------
cols = st.columns(3)

for idx, row in df.iterrows():
    with cols[idx % 3]:
        st.markdown(
            f"""
            <div style="
                border:1px solid #e6e6e6;
                border-radius:14px;
                padding:18px;
                margin-bottom:20px;
                box-shadow:0 4px 10px rgba(0,0,0,0.05);
            ">
                <h4>{row.get('Name','')}</h4>
                <h3 style="color:#c00000">{row.get('Blood Group','')}</h3>
                <p>📍 {row.get('Area','')}, {row.get('City','')}</p>
                <p>🩸 {row.get('Donations',0)} donations</p>
                <p>
                    {"🟢 Available" if row.get("Available")=="Yes" else "🔴 Unavailable"}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        c1, c2 = st.columns(2)
        with c1:
            st.button("📞 Contact", key=f"call_{idx}")
        with c2:
            st.button("🚨 Request", key=f"req_{idx}")
