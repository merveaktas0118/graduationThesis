import sqlite3

DB_NAME = "kuyumcu.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = connect_db()
    cursor = conn.cursor()

    # Müşteriler
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
    """)

    # Altın kayıtları
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        record_type TEXT,
        gold_type TEXT,
        gram REAL,
        note TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(id)
    )
    """)

    conn.commit()
    conn.close()


# ===================== RECORD =====================
def add_record(customer_id, record_type, gold_type, gram, note):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO records (customer_id, record_type, gold_type, gram, note)
    VALUES (?, ?, ?, ?, ?)
    """, (customer_id, record_type, gold_type, gram, note))

    conn.commit()
    conn.close()


def get_records_by_customer(customer_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, record_type, gold_type, gram, note
    FROM records
    WHERE customer_id = ?
    """, (customer_id,))

    records = cursor.fetchall()
    conn.close()
    return records


def delete_record(record_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM records WHERE id = ?",
        (record_id,)
    )

    conn.commit()
    conn.close()


# ===================== CUSTOMER =====================

def add_customer(name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO customers (name) VALUES (?)",
        (name,)
    )

    conn.commit()
    conn.close()


def get_customers():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT id, name FROM customers")
    customers = cursor.fetchall()

    conn.close()
    return customers



def delete_customer(customer_id):
    conn = connect_db()
    cursor = conn.cursor()

    # Önce müşterinin kayıtları silinir
    cursor.execute(
        "DELETE FROM records WHERE customer_id = ?",
        (customer_id,)
    )

    # Sonra müşteri silinir
    cursor.execute(
        "DELETE FROM customers WHERE id = ?",
        (customer_id,)
    )

    conn.commit()
    conn.close()
