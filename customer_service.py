from database import connect_db

def add_customer(name, phone, description):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO customers (name, phone, description) VALUES (?, ?, ?)",
        (name, phone, description)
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
    cursor.execute("DELETE FROM customers WHERE id = ?", (customer_id,))
    cursor.execute("DELETE FROM records WHERE customer_id = ?", (customer_id,))
    conn.commit()
    conn.close()
