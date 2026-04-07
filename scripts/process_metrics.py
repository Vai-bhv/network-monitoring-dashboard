import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("data/network_metrics.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Basic derived metrics
df["hour"] = df["timestamp"].dt.hour
df["day_of_week"] = df["timestamp"].dt.day_name()

# Rule-based anomaly for latency
latency_threshold = df["latency_ms"].mean() + 2 * df["latency_ms"].std()
df["latency_anomaly"] = df["latency_ms"] > latency_threshold

# ML-based anomaly for traffic volume
traffic_model = IsolationForest(contamination=0.03, random_state=42)
traffic_preds = traffic_model.fit_predict(df[["traffic_volume_mb"]])
df["traffic_anomaly"] = traffic_preds == -1

# Optional overall severity score
df["severity_score"] = (
    (df["latency_ms"] / df["latency_ms"].max()) * 0.4 +
    (df["packet_loss_pct"] / max(df["packet_loss_pct"].max(), 1)) * 0.3 +
    (df["traffic_volume_mb"] / df["traffic_volume_mb"].max()) * 0.3
).round(3)

df.to_csv("data/network_metrics_processed.csv", index=False)
print("Saved data/network_metrics_processed.csv")