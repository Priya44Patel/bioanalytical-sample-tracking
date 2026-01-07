import streamlit as st
import pandas as pd
from database import get_connection

def show_dashboard():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM samples", conn)
    conn.close()

    # ---------- LOGOUT ----------
    col1, col2 = st.columns([6, 1])
    with col2:
        if st.button("Logout"):
            st.session_state.user = None
            st.rerun()

    if df.empty:
        st.info("No samples available")
        return

    # ---------- FILTER ----------
    st.subheader("Filter Samples")
    projects = ["All"] + sorted(df["project"].unique().tolist())
    selected_project = st.selectbox("Project", projects)

    if selected_project != "All":
        df = df[df["project"] == selected_project]

    # ---------- METRICS ----------
    st.subheader("Metrics")

    total = len(df)
    analyzed = len(df[df.status == "ANALYZED"])
    received = len(df[df.status == "RECEIVED"])
    freeze_thaw_total = int(df["freeze_thaw_count"].sum())

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Samples", total)
    c2.metric("Received", received)
    c3.metric("Analyzed", analyzed)
    #c4.metric("Total Freeze–Thaws", freeze_thaw_total)

    # ---------- TABLE ----------
    st.subheader("Sample Table")

    df_display = df.reset_index(drop=True)
    df_display.index += 1
    df_display.index.name = "#"

    st.dataframe(df_display)

    # ---------- DOWNLOADS ----------
    st.subheader("Download CSV")

    st.download_button(
        "Download PENDING ANALYSIS SAMPLES",
        df_display[df_display.status == "RECEIVED"].to_csv(index=True),
        "pending_samples.csv"
    )

    st.download_button(
        "Download ANALYZED",
        df_display[df_display.status == "ANALYZED"].to_csv(index=True),
        "analyzed_samples.csv"
    )
