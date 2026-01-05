import sqlite3
from datetime import datetime, timedelta

conn = sqlite3.connect("incidents.db")
cur = conn.cursor()

# Function to assign team based on severity
def assign_team(severity):
    if severity == "P1":
        return "L3 Infra"
    elif severity == "P2":
        return "L2 Infra"
    else:
        return "NOC L1"

# Function to escalate if incident is old
def escalate_incidents():
    cur.execute("SELECT id, time, severity, alert, status FROM incidents WHERE status='OPEN'")
    incidents = cur.fetchall()
    for inc in incidents:
        inc_id, inc_time, severity, alert, status = inc
        inc_time_dt = datetime.fromisoformat(inc_time)
        now = datetime.now()
        elapsed = now - inc_time_dt

        # Example: escalate if P2 open > 5 minutes
        if severity == "P2" and elapsed > timedelta(minutes=5):
            new_team = "L3 Infra"
            print(f"Escalating Incident {inc_id} to {new_team}")
        else:
            assigned_team = assign_team(severity)
            print(f"Incident {inc_id} assigned to {assigned_team}")

escalate_incidents()
