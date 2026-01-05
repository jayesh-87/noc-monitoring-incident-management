import sqlite3
from datetime import datetime

# Connect to SQLite DB (creates if not exists)
conn = sqlite3.connect("incidents.db")
cur = conn.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS incidents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    time TEXT,
    severity TEXT,
    alert TEXT,
    status TEXT
)
""")

# Function to create incident
def create_incident(alert, severity):
    cur.execute("""
    INSERT INTO incidents VALUES (NULL, ?, ?, ?, ?)
    """, (datetime.now(), severity, alert, "OPEN"))
    conn.commit()
    print(f"Incident created: {alert} ({severity})")

# Simulate ticket creation from alert
create_incident("HighCPUUsage", "P2")

