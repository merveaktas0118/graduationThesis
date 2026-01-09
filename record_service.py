from database import connect_db


def add_record(customer_id, record_type, gold_type, gram, note):
    """
    Müşteriye BORÇ veya EMANET kaydı ekler
    Gerçek değer GRAM olarak tutulur
    """
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO records (customer_id, record_type, gold_type, gram, note)
        VALUES (?, ?, ?, ?, ?)
        """,
        (customer_id, record_type, gold_type, gram, note)
    )

    conn.commit()
    conn.close()


def get_records_by_customer(customer_id):
    """
    Seçili müşteriye ait tüm altın kayıtlarını getirir
    (GRAM esaslı)
    """
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT record_type, gold_type, gram, note
        FROM records
        WHERE customer_id = ?
        """,
        (customer_id,)
    )

    records = cursor.fetchall()
    conn.close()
    return records


def delete_record(record_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM records WHERE id=?", (record_id,))
    conn.commit()
    conn.close()
