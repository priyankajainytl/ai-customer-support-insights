import sqlite3

def save_complaint(
    complaint,
    category,
    sentiment,
    summary,
    response
):

    conn = sqlite3.connect("support_system.db")

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO complaints
    (complaint, category, sentiment, summary, response)

    VALUES (?, ?, ?, ?, ?)
    """, (
        complaint,
        category,
        sentiment,
        summary,
        response
    ))

    conn.commit()
    conn.close()