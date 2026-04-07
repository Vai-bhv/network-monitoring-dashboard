import pandas as pd
from elasticsearch import Elasticsearch, helpers

INDEX_NAME = "network-metrics"

es = Elasticsearch("http://localhost:9200")

df = pd.read_csv("data/network_metrics_processed.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"], utc=False)

mapping = {
    "mappings": {
        "properties": {
            "timestamp": {"type": "date"},
            "device_id": {"type": "keyword"},
            "region": {"type": "keyword"},
            "latency_ms": {"type": "float"},
            "throughput_mbps": {"type": "float"},
            "packet_loss_pct": {"type": "float"},
            "traffic_volume_mb": {"type": "float"},
            "status": {"type": "keyword"},
            "hour": {"type": "integer"},
            "day_of_week": {"type": "keyword"},
            "latency_anomaly": {"type": "boolean"},
            "traffic_anomaly": {"type": "boolean"},
            "severity_score": {"type": "float"}
        }
    }
}

if es.indices.exists(index=INDEX_NAME):
    es.indices.delete(index=INDEX_NAME)

es.indices.create(index=INDEX_NAME, body=mapping)

actions = []
for _, row in df.iterrows():
    actions.append({
        "_index": INDEX_NAME,
        "_source": {
            "timestamp": row["timestamp"].isoformat(),
            "device_id": row["device_id"],
            "region": row["region"],
            "latency_ms": float(row["latency_ms"]),
            "throughput_mbps": float(row["throughput_mbps"]),
            "packet_loss_pct": float(row["packet_loss_pct"]),
            "traffic_volume_mb": float(row["traffic_volume_mb"]),
            "status": row["status"],
            "hour": int(row["hour"]),
            "day_of_week": row["day_of_week"],
            "latency_anomaly": bool(row["latency_anomaly"]),
            "traffic_anomaly": bool(row["traffic_anomaly"]),
            "severity_score": float(row["severity_score"])
        }
    })

helpers.bulk(es, actions)
print(f"Ingested {len(actions)} documents into {INDEX_NAME}")