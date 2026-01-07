import streamlit as st
from auth import authenticate
from services import receive_samples_from_csv, analyze_samples_from_csv, reset_system
from dashboard import show_dashboard

st.title("Bioanalytical Mini-LIMS")

# ---------- SESSION ----------
if "user" not in st.session_state:
    st.session_state.user = None

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

# ---------- LOGIN ----------
if not st.session_state.user:
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = authenticate(username, password)
        if user:
            st.session_state.user = user
            st.session_state.analysis_done = False
            st.rerun()
        else:
            st.error("Invalid credentials")

    st.stop()

user = st.session_state.user

# ---------- TABS ----------
tabs = ["Dashboard"]
if user["role"] == "ADMIN":
    tabs.insert(0, "Admin")
if user["role"] == "ANALYST":
    tabs.insert(0, "Analyst")

tab_objs = st.tabs(tabs)
idx = 0

# ---------- ADMIN ----------
if user["role"] == "ADMIN":
    with tab_objs[idx]:
        st.subheader("Receive Samples")

        file = st.file_uploader("Upload Sample Receipt CSV", type="csv", key="receive_csv")
        if file:
            receive_samples_from_csv(file, user["username"])
            st.success("Samples received")
            st.rerun()

        if st.button("⚠ Reset System"):
            reset_system()
            st.warning("All sample data cleared")
            st.session_state.analysis_done = False
            st.rerun()
    idx += 1

# ---------- ANALYST ----------
if user["role"] == "ANALYST":
    with tab_objs[idx]:
        st.subheader("Analyze Samples")

        csv = st.file_uploader(
            "Upload Analyzed Samples CSV",
            type="csv",
            key="analyze_csv"
        )

        if csv and not st.session_state.analysis_done:
            analyze_samples_from_csv(csv)
            st.session_state.analysis_done = True
            st.success("Analysis recorded (freeze–thaw updated once)")
            st.rerun()

        if not csv:
            st.session_state.analysis_done = False

    idx += 1

# ---------- DASHBOARD ----------
with tab_objs[idx]:
    show_dashboard()
