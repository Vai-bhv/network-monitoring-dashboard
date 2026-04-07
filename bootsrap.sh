#!/bin/bash
set -e

echo "Setting up project..."

python3 -m venv venv
./venv/bin/pip install --upgrade pip
./venv/bin/pip install -r requirements.txt

docker compose up -d

echo "Waiting for Elasticsearch to start..."
sleep 20

./venv/bin/python scripts/generate_sample_data.py
./venv/bin/python scripts/process_metrics.py
./venv/bin/python scripts/ingest_to_elasticsearch.py

echo "Project is ready."
echo "Kibana: http://localhost:5601"