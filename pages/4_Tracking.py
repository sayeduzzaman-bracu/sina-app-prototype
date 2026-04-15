import streamlit as st
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from db.database import init_db, get_booking_by_code

st.set_page_config(page_title="Track Ambulance", page_icon="📍", layout="wide")

init_db()

st.title("📍 Track Ambulance")
st.caption("Track booking status and assigned ambulance")

booking_code = st.text_input("Enter Booking ID", placeholder="Example: BKG-ABC123")

if st.button("Track Booking", use_container_width=True):
    if not booking_code:
        st.warning("Please enter a booking ID")
    else:
        booking = get_booking_by_code(booking_code.strip())

        if not booking:
            st.error("Booking not found")
        else:
            st.success("Tracking details found")

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Booking Info")
                st.write(f"**Booking ID:** {booking['booking_code']}")
                st.write(f"**Customer:** {booking['customer_name']}")
                st.write(f"**Phone:** {booking['phone']}")
                st.write(f"**Urgency:** {booking['urgency_type']}")
                st.write(f"**Origin:** {booking['origin']}")
                st.write(f"**Destination:** {booking['destination']}")

            with col2:
                st.subheader("Ambulance Info")
                st.write(f"**Assigned Vehicle:** {booking['assigned_vehicle'] or 'Not assigned yet'}")
                st.write(f"**Driver:** {booking['driver_name'] or 'Not assigned yet'}")
                st.write(f"**Driver Phone:** {booking['driver_phone'] or 'Not assigned yet'}")
                st.write(f"**Assignment Type:** {booking['assignment_type'] or 'N/A'}")
                st.write(f"**Supplier:** {booking['supplier_name'] or 'N/A'}")

            st.markdown("---")
            st.subheader("Current Status")

            status = booking["status"]

            if status == "Pending":
                st.warning("⏳ Pending")
            elif status == "Assigned":
                st.info("✅ Assigned")
            elif status == "On the way":
                st.info("🚑 On the way")
            elif status == "Reached pickup":
                st.success("📍 Reached pickup")
            elif status == "Trip started":
                st.success("🛣️ Trip started")
            elif status == "Trip completed":
                st.success("🏁 Trip completed")
            else:
                st.write(status)

            st.markdown("---")
            st.subheader("Service Options")

            options = []
            if booking["oxygen_needed"]:
                options.append("Oxygen Needed")
            if booking["icu_ambulance"]:
                options.append("ICU Ambulance")
            if booking["nurse_needed"]:
                options.append("Nurse Assistance")
            if booking["doctor_assistance"]:
                options.append("Dr. Assistance")

            if options:
                for item in options:
                    st.write(f"- {item}")
            else:
                st.write("No special service selected")

            if booking["note"]:
                st.markdown("---")
                st.subheader("Note")
                st.write(booking["note"])

            st.markdown("---")
            st.subheader("Fare Info")
            st.write(f"**Estimated Fare:** ৳ {booking['estimated_fare']}")
            st.write(f"**Discount:** ৳ {booking['discount_amount']}")
            st.write(f"**Final Fare:** ৳ {booking['final_fare']}")