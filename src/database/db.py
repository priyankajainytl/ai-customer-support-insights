import sqlite3

# Connect to database
conn = sqlite3.connect("support_system.db")

cursor = conn.cursor()

# Create complaints table
cursor.execute("""
CREATE TABLE IF NOT EXISTS complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    complaint TEXT,
    category TEXT,
    sentiment TEXT,
    summary TEXT,
    response TEXT
)
""")

conn.commit()

conn.close()

print("✅ Database and table created successfully.")