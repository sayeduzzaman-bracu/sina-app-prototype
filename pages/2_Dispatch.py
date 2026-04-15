import streamlit as st
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from db.database import (
    init_db,
    get_all_bookings,
    get_all_vehicles,
    assign_vehicle,
    update_booking_status,
)

st.set_page_config(page_title="Dispatch Panel", page_icon="🚑", layout="wide")

init_db()

st.title("🚑 Dispatch Panel")
st.caption("Assign own or external ambulance")

bookings = get_all_bookings()
vehicles = get_all_vehicles()

if not bookings:
    st.warning("No bookings found")
    st.stop()

booking_options = [b["booking_code"] for b in bookings]
selected_booking = st.selectbox("Select Booking", booking_options)

booking_data = next(b for b in bookings if b["booking_code"] == selected_booking)

left, right = st.columns(2)

with left:
    st.subheader("Booking Details")
    st.write(f"**Booking ID:** {booking_data['booking_code']}")
    st.write(f"**Customer:** {booking_data['customer_name']}")
    st.write(f"**Phone:** {booking_data['phone']}")
    st.write(f"**Origin:** {booking_data['origin']}")
    st.write(f"**Destination:** {booking_data['destination']}")
    st.write(f"**Current Status:** {booking_data['status']}")

with right:
    st.subheader("Assign Ambulance")

    assignment_type = st.radio(
        "Assignment Type",
        ["Own Ambulance", "External Ambulance"],
        horizontal=True
    )

    if assignment_type == "Own Ambulance":
        available_vehicles = [
            v["vehicle_code"] for v in vehicles if v["status"] == "Available"
        ]

        if available_vehicles:
            selected_vehicle = st.selectbox(
                "Choose Available Ambulance",
                available_vehicles
            )

            selected_vehicle_data = next(
                v for v in vehicles if v["vehicle_code"] == selected_vehicle
            )

            driver_name = selected_vehicle_data["driver_name"]
            driver_phone = selected_vehicle_data["driver_phone"]

            st.write(f"**Driver:** {driver_name}")
            st.write(f"**Driver Phone:** {driver_phone}")

            if st.button("Assign Own Ambulance", use_container_width=True):
                assign_vehicle(
                    selected_booking,
                    selected_vehicle,
                    driver_name,
                    driver_phone,
                    assignment_type="Own",
                    supplier_name=None
                )
                st.success(f"{selected_vehicle} assigned successfully")
        else:
            st.warning("No available own ambulances")

    else:
        supplier_name = st.text_input("Supplier Name")
        external_vehicle = st.text_input("External Ambulance Code / Plate")
        external_driver = st.text_input("External Driver Name")
        external_phone = st.text_input("External Driver Phone")

        if st.button("Assign External Ambulance", use_container_width=True):
            if not supplier_name or not external_vehicle or not external_driver or not external_phone:
                st.warning("Please fill all external ambulance fields")
            else:
                assign_vehicle(
                    selected_booking,
                    external_vehicle,
                    external_driver,
                    external_phone,
                    assignment_type="External",
                    supplier_name=supplier_name
                )
                st.success(f"External ambulance assigned for {selected_booking}")

st.markdown("---")

st.subheader("Update Booking Status")

new_status = st.selectbox(
    "Select New Status",
    [
        "Pending",
        "Assigned",
        "On the way",
        "Reached pickup",
        "Trip started",
        "Trip completed",
    ]
)

if st.button("Update Status", use_container_width=True):
    update_booking_status(selected_booking, new_status)
    st.success(f"Booking {selected_booking} updated to '{new_status}'")