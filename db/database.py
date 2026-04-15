import sqlite3
from pathlib import Path

DB_PATH = Path("data/ambulance.db")


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            booking_code TEXT NOT NULL UNIQUE,
            customer_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            urgency_type TEXT NOT NULL,
            origin TEXT NOT NULL,
            destination TEXT NOT NULL,
            oxygen_needed INTEGER DEFAULT 0,
            icu_ambulance INTEGER DEFAULT 0,
            nurse_needed INTEGER DEFAULT 0,
            doctor_assistance INTEGER DEFAULT 0,
            note TEXT,
            estimated_fare REAL DEFAULT 0,
            discount_amount REAL DEFAULT 0,
            final_fare REAL DEFAULT 0,
            status TEXT DEFAULT 'Pending',
            assigned_vehicle TEXT,
            driver_name TEXT,
            driver_phone TEXT,
            payment_method TEXT,
            payment_status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_code TEXT NOT NULL UNIQUE,
            driver_name TEXT,
            driver_phone TEXT,
            status TEXT DEFAULT 'Available',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def create_user(name, phone):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO users (name, phone)
        VALUES (?, ?)
    """, (name, phone))

    conn.commit()
    conn.close()


def create_booking(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO bookings (
            booking_code,
            customer_name,
            phone,
            urgency_type,
            origin,
            destination,
            oxygen_needed,
            icu_ambulance,
            nurse_needed,
            doctor_assistance,
            note,
            estimated_fare,
            discount_amount,
            final_fare,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["booking_code"],
        data["customer_name"],
        data["phone"],
        data["urgency_type"],
        data["origin"],
        data["destination"],
        int(data.get("oxygen_needed", False)),
        int(data.get("icu_ambulance", False)),
        int(data.get("nurse_needed", False)),
        int(data.get("doctor_assistance", False)),
        data.get("note", ""),
        data.get("estimated_fare", 0),
        data.get("discount_amount", 0),
        data.get("final_fare", 0),
        data.get("status", "Pending"),
    ))

    conn.commit()
    conn.close()


def get_all_bookings():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM bookings
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def get_booking_by_code(booking_code):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM bookings
        WHERE booking_code = ?
    """, (booking_code,))

    row = cursor.fetchone()
    conn.close()
    return row


def update_booking_status(booking_code, new_status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE bookings
        SET status = ?
        WHERE booking_code = ?
    """, (new_status, booking_code))

    conn.commit()
    conn.close()


def assign_vehicle(booking_code, vehicle_code, driver_name, driver_phone, assignment_type="Own", supplier_name=None):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE bookings
        SET assigned_vehicle = ?,
            driver_name = ?,
            driver_phone = ?,
            assignment_type = ?,
            supplier_name = ?,
            status = 'Assigned'
        WHERE booking_code = ?
    """, (vehicle_code, driver_name, driver_phone, assignment_type, supplier_name, booking_code))

    conn.commit()
    conn.close()

def create_vehicle(vehicle_code, driver_name, driver_phone, status="Available"):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO vehicles (vehicle_code, driver_name, driver_phone, status)
        VALUES (?, ?, ?, ?)
    """, (vehicle_code, driver_name, driver_phone, status))

    conn.commit()
    conn.close()


def get_all_vehicles():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM vehicles
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def seed_demo_vehicles():
    create_vehicle("AMB-01", "Kamal", "01700000001")
    create_vehicle("AMB-02", "Hasan", "01700000002")
    create_vehicle("AMB-03", "Jahid", "01700000003", status="Busy")


if __name__ == "__main__":
    init_db()
    seed_demo_vehicles()
    print("Database initialized successfully.")