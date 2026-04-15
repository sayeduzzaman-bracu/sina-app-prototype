import streamlit as st
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parent.parent))

from db.database import init_db, create_user, create_booking

st.set_page_config(page_title="Booking", page_icon="🚑", layout="wide")

init_db()

st.title("🚑 Ambulance Booking")

emergency_type = st.radio(
    "Select Service Urgency",
    ["Normal", "High Emergency"],
    horizontal=True
)

if emergency_type == "High Emergency":
    st.error("⚠️ High Emergency detected. Please call immediately for faster response.")
    st.markdown("### 📞 Contact: **01961519631**")

st.markdown("---")
st.subheader("Booking Form")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Customer Name")
    phone = st.text_input("Phone Number")

with col2:
    origin = st.text_input("Origin")
    destination = st.text_input("Destination")

st.markdown("### Service Options")

opt1, opt2 = st.columns(2)

with opt1:
    oxygen = st.checkbox("Oxygen Needed")
    icu = st.checkbox("ICU Ambulance")

with opt2:
    nurse = st.checkbox("Nurse Assistance")
    doctor = st.checkbox("Dr. Assistance")

note = st.text_area("Note (optional)")

st.info("Fees may increase for special service type")

def calc_demo():
    fare = 500
    if oxygen:
        fare += 100
    if icu:
        fare += 200
    if nurse:
        fare += 150
    if doctor:
        fare += 200
    return fare

if "estimated_fare" not in st.session_state:
    st.session_state.estimated_fare = None

if st.button("Calculate Fare", use_container_width=True):
    if not name or not phone or not origin or not destination:
        st.warning("Please fill all required fields")
    else:
        st.session_state.estimated_fare = calc_demo()

if st.session_state.estimated_fare is not None:
    fare = st.session_state.estimated_fare

    st.success("Estimated Fare")
    st.write(f"💰 **৳ {fare}**")

    if st.button("Confirm Booking", use_container_width=True):
        booking_code = f"BKG-{uuid4().hex[:6].upper()}"

        create_user(name, phone)

        booking_data = {
            "booking_code": booking_code,
            "customer_name": name,
            "phone": phone,
            "urgency_type": emergency_type,
            "origin": origin,
            "destination": destination,
            "oxygen_needed": oxygen,
            "icu_ambulance": icu,
            "nurse_needed": nurse,
            "doctor_assistance": doctor,
            "note": note,
            "estimated_fare": fare,
            "discount_amount": 0,
            "final_fare": fare,
            "status": "Pending",
        }

        create_booking(booking_data)

        st.success("Booking Created Successfully")
        st.code(
            f"""
Booking Code: {booking_code}
Customer: {name}
Phone: {phone}
Urgency: {emergency_type}
Origin: {origin}
Destination: {destination}
Estimated Fare: ৳ {fare}
Status: Pending
            """.strip()
        )