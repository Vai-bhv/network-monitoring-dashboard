# 📡 Network Monitoring Dashboard

An end-to-end network observability pipeline built using **Python, Elasticsearch, and Kibana**.  
This project simulates real-world network monitoring systems by collecting, processing, analyzing, and visualizing network performance metrics.

---

## 🚀 Overview

This project demonstrates how modern monitoring systems work:

It provides insights into:

- Network latency
- Throughput performance
- Packet loss
- Traffic volume
- System health & anomalies

---

## ⚙️ Features

- 📊 Time-series analysis of network metrics
- 🚨 Anomaly detection using statistical thresholds + Isolation Forest
- 📈 Interactive Kibana dashboards
- 🧠 KPI monitoring (latency, throughput, packet loss, traffic, anomalies)
- 🔍 Device-level and region-level insights
- ⚡ Automated pipeline using `bootstrap.sh`

---

## 🏗️ Tech Stack

- **Python** (Pandas, NumPy, Scikit-learn)
- **Elasticsearch** (data indexing & querying)
- **Kibana** (visualization & dashboards)
- **Docker Compose** (infrastructure)
- **Shell scripting** (automation)

---

## 📁 Project Structure
networkMonitoringDashboard/
│
├── data/
│ ├── network_metrics.csv
│ └── network_metrics_processed.csv
│
├── scripts/
│ ├── generate_sample_data.py # Data generation (Extract)
│ ├── process_metrics.py # Processing + anomaly detection (Transform)
│ └── ingest_to_elasticsearch.py # Indexing into Elasticsearch (Load)
│
├── docker-compose.yml
├── requirements.txt
├── bootstrap.sh # One-command setup + pipeline
└── README.md

## ⚡ Quick Start (Recommended)

Run everything with a **single command**:

```bash
chmod +x bootstrap.sh
./bootstrap.sh

This will:

Create virtual environment
Install dependencies
Start Elasticsearch & Kibana
Generate dataset
Process metrics
Ingest data into Elasticsearch

🌐 Access Dashboard

After setup:

👉 Open Kibana:

http://localhost:5601

Then:

Go to Dashboards
Open your saved dashboard

🔁 Manual Execution (Optional)

If you want to run step-by-step:

# Start services
docker compose up -d

# Activate environment (optional)
source venv/bin/activate

# Run pipeline
python scripts/generate_sample_data.py
python scripts/process_metrics.py
python scripts/ingest_to_elasticsearch.py

📊 Dashboard Overview

The dashboard is structured like a real monitoring system:

🔝 KPI Panels (Top Row)

High-level system health indicators:

Average Latency → overall network delay
Average Throughput → data transfer efficiency
Average Packet Loss → reliability metric
Total Traffic Volume → network usage
Total Anomalies → detected issues in system
👉 These provide an instant snapshot of system health

📈 Time-Series Analysis
Average Latency Over Time
    Shows latency trends across time
    Helps identify spikes or instability

Average Throughput Over Time
    Tracks bandwidth performance
    Detects performance degradation

Traffic Volume Over Time
    Displays traffic spikes and usage patterns
    Useful for capacity planning

📉 Comparative Analysis
Average Packet Loss by Region
    Compares network reliability across regions
    Helps identify problematic geographic zones

🚨 Anomaly Analysis
Anomalies by Device
    Shows which devices generate the most anomalies
    Helps identify unstable infrastructure

🟢 System Health
Healthy vs Degraded Status
    Displays ratio of healthy vs degraded states
    Quick system-wide health overview

📋 Incident Analysis
Top Severity Events Table
    Lists highest severity network incidents
    Includes:
        Device
        Region
        Latency spikes
        Packet loss
        Traffic surges
    Sorted by severity for prioritization

🧠 Anomaly Detection

Two approaches used:
    Rule-based detection
        High latency
        High packet loss
    Machine Learning (Isolation Forest)
        Detects abnormal traffic patterns

🔄 Data Pipeline

The pipeline follows standard data engineering stages:
Extract: scripts/generate_sample_data.py 
    Generate synthetic network data
Transform: scripts/ingest_to_elasticsearch.py 
    Feature engineering
    Anomaly detection
Load : scripts/process_metrics.py
    Index data into Elasticsearch

