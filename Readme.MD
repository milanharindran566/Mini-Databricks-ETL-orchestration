# Mini Databricks-Style ETL Job Orchestration

## Overview
A Python-based ETL pipeline that simulates **Databricks-style job orchestration** with dependent jobs and failure handling.  
The pipeline processes **food delivery order events** and produces **analytics-ready metrics**.

---

## Architecture
Bronze (Raw Data)  
→ Silver (Cleaned Data)  
→ Gold (Aggregated Metrics)

Each stage is implemented as an independent job, executed sequentially by an orchestrator.

---

## Project Structure
```
mini_databricks_orchestration/
├── data/
│   ├── raw/
│   ├── processed/
│   └── analytics/
├── jobs/
│   ├── job1_ingest.py
│   ├── job2_transform.py
│   └── job3_aggregate.py
├── orchestrator.py
├── requirements.txt
└── README.md
```

---

## Key Concepts
- ETL pipeline design  
- Job dependency management  
- Failure handling  
- Bronze–Silver–Gold architecture  

---

## How to Run
```bash
pip install -r requirements.txt
python orchestrator.py
```

---

## Output
- Raw order events (Bronze)
- Cleaned order data (Silver)
- Daily city-level revenue & order metrics (Gold)

---

## Author
Milan Harindran  
Aspiring Data Engineer | ETL | Databricks | Spark | SQL
