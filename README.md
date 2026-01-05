# NOC Project README Placeholder
# End-to-End NOC Monitoring & Incident Management System

This project simulates a mini NOC environment with **real-time infrastructure monitoring, alerting, incident management, automation, and KPI tracking**.

##  Features

- **Infrastructure Monitoring:** CPU, Memory, Disk, and Application uptime using Prometheus + Node Exporter
- **Alerting:** Threshold-based alerts (e.g., CPU > 80%) sent to Prometheus Alert Manager
- **Incident Management:** Python-based ticket system (SQLite) simulating ITSM workflows
- **Escalation:** Auto-assign incidents to L1/L2/L3 teams based on severity and SLA
- **Automation:** Shift-left fixes (e.g., restart service, clear logs)
- **Dashboard:** Grafana dashboards for real-time visualization
- **KPI Tracking:** MTTR, MTTD, total incidents

## 🛠️ Tech Stack

- **Monitoring:** Prometheus, Node Exporter
- **Visualization:** Grafana
- **Scripting:** Python, Bash
- **Database:** SQLite
- **OS:** Linux (Ubuntu)

##  Project Structure

noc-project/
├── prometheus/
│   ├── prometheus.yml           # Prometheus configuration
│   ├── alert_rules.yml          # Alert rules
│   └── Graph_prometheus.png       # Optional screenshot of Prometheus targets
├── grafana/
│   ├── dashboards/              # Exported dashboards JSON
│   │   └──NOC - Infrastructure Monitoring Dashboard.json
│   └── screenshots/             # Grafana dashboard
├── scripts/
│   ├── incident_creator.py      # Auto ticket creation
│   ├── incident_escalation.py   # Escalation logic
│   └── auto_fix.sh              # Automation scripts
├── database/
│   └── incidents.db             # Sample incident tickets
├── docs/
│   ├── SOP.pdf                  # Standard Operating 
Doc
│   ├── runbook.pdf              # Incident runbook
│   └── architecture.png         # Architecture diagram
├── README.md
└── LICENSE


---

## 🧩 Features

- **Infrastructure Monitoring**: CPU, memory, disk, and application uptime using Prometheus + Node Exporter
- **Alerting**: Threshold-based alerts (e.g., CPU > 80%) via Prometheus
- **Incident Management**: Python-based ticket system (SQLite) simulating ITSM workflows
- **Escalation Logic**: Automatic assignment to L1, L2, L3 teams based on severity and SLA
- **Automation (Shift-Left)**: Automatic fixes like restarting services or clearing logs
- **Dashboard**: Grafana visualization of metrics and incidents
- **KPI Tracking**: MTTR (Mean Time To Repair), MTTD (Mean Time To Detect), total incidents

---

## 🛠️ Tech Stack

- **Monitoring**: Prometheus, Node Exporter  
- **Visualization**: Grafana  
- **Scripting**: Python, Bash  
- **Database**: SQLite  
- **OS**: Linux (Ubuntu)

---

## 🚀 Setup & Usage

### 1️⃣ Install and Run Monitoring

1. Install **Node Exporter**, **Prometheus**, and **Grafana** on Ubuntu.  
2. Place `prometheus.yml` and `alert_rules.yml` in `prometheus/`.  
3. Start Prometheus:
   ```bash
   ./prometheus --config.file=prometheus/prometheus.yml
