import streamlit as st

st.set_page_config(page_title="Ambulance System", page_icon="🚑", layout="wide")

st.title("🚑 Smart Ambulance Service System")
st.caption("Prototype web app for ambulance booking, dispatch, tracking, and admin management")

st.markdown("---")

st.subheader("Modules")

col1, col2 = st.columns(2)

with col1:
    st.info("📌 Booking Page\n\nCreate ambulance booking requests")
    st.info("📌 Dispatch Panel\n\nAssign ambulance and update trip status")

with col2:
    st.info("📌 Tracking Page\n\nTrack booking status and ambulance progress")
    st.info("📌 Dashboard\n\nView admin summary and recent bookings")

st.markdown("---")

st.success("Use the left sidebar to open the system pages.")