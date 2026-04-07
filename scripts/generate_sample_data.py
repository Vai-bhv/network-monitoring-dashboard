from datetime import datetime, timedelta
import numpy as np
import pandas as pd

np.random.seed(42)

rows = 3000
start_time = datetime.now() - timedelta(days=7)

timestamps = [start_time + timedelta(minutes=5*i) for i in range(rows)]
devices = np.random.choice(["router-1", "router-2", "switch-1", "switch-2", "firewall-1"], rows)
regions = np.random.choice(["us-east", "us-west", "eu-central", "ap-south"], rows)

latency = np.random.normal(40, 10, rows).clip(5, 200)
throughput = np.random.normal(120, 25, rows).clip(10, 500)
packet_loss = np.random.normal(1.2, 0.8, rows).clip(0, 12)
traffic_volume = np.random.normal(900, 250, rows).clip(50, 4000)

# inject anomalies
for i in np.random.choice(range(rows), size=80, replace=False):
    latency[i] += np.random.uniform(60, 150)

for i in np.random.choice(range(rows), size=70, replace=False):
    traffic_volume[i] += np.random.uniform(1000, 2500)

status = np.where((latency > 100) | (packet_loss > 5), "degraded", "healthy")

df = pd.DataFrame({
    "timestamp": timestamps,
    "device_id": devices,
    "region": regions,
    "latency_ms": latency.round(2),
    "throughput_mbps": throughput.round(2),
    "packet_loss_pct": packet_loss.round(2),
    "traffic_volume_mb": traffic_volume.round(2),
    "status": status
})

df.to_csv("data/network_metrics.csv", index=False)
print("Saved data/network_metrics.csv")