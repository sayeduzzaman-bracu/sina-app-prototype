import streamlit as st

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

st.title("📊 Admin Dashboard")
st.caption("Prototype owner/admin overview")

# ---------- Demo Stats ----------
total_bookings = 24
pending_bookings = 5
active_trips = 7
completed_trips = 12
total_revenue = 18500

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Bookings", total_bookings)

with col2:
    st.metric("Pending", pending_bookings)

with col3:
    st.metric("Active Trips", active_trips)

with col4:
    st.metric("Completed", completed_trips)

st.markdown("---")

revenue_col, note_col = st.columns([1, 1])

with revenue_col:
    st.subheader("Revenue Overview")
    st.metric("Estimated Revenue", f"৳ {total_revenue}")

with note_col:
    st.subheader("System Note")
    st.info("Payment integration is not connected yet. Revenue shown is prototype/demo data.")

st.markdown("---")

st.subheader("Recent Bookings")

bookings = [
    {
        "booking_id": "BKG-001",
        "customer": "Rahim Uddin",
        "phone": "01700000001",
        "origin": "Dhanmondi",
        "destination": "Square Hospital",
        "status": "On the way",
        "fare": 800,
    },
    {
        "booking_id": "BKG-002",
        "customer": "Sadia Islam",
        "phone": "01700000002",
        "origin": "Uttara",
        "destination": "CMH",
        "status": "Trip started",
        "fare": 950,
    },
    {
        "booking_id": "BKG-003",
        "customer": "Karim Mia",
        "phone": "01700000003",
        "origin": "Mirpur",
        "destination": "Popular Hospital",
        "status": "Completed",
        "fare": 700,
    },
]

for booking in bookings:
    with st.container():
        st.markdown(f"### {booking['booking_id']}")
        c1, c2, c3 = st.columns([2, 2, 1])

        with c1:
            st.write(f"**Customer:** {booking['customer']}")
            st.write(f"**Phone:** {booking['phone']}")

        with c2:
            st.write(f"**Origin:** {booking['origin']}")
            st.write(f"**Destination:** {booking['destination']}")

        with c3:
            st.write(f"**Status:** {booking['status']}")
            st.write(f"**Fare:** ৳ {booking['fare']}")

        st.markdown("---")

st.subheader("Quick View")

q1, q2 = st.columns(2)

with q1:
    st.success("Available ambulances: 3")

with q2:
    st.warning("Busy ambulances: 2")