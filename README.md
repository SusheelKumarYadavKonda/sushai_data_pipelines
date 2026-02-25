# Data Pipelines

A self-hosted, production-grade data platform built on Apache Airflow.
Reference repository for building, learning, and reusing data pipeline patterns.

## What's Inside

| Folder | Purpose |
|---|---|
| `dags/` | Airflow DAGs — one pipeline pattern per file |
| `plugins/` | Custom Airflow operators and hooks |
| `workloads/` | Code that runs inside Docker images (Spark jobs, dbt models, ingestion scripts) |
| `infra/docker/` | Dockerfiles — one per workload type |
| `include/sql/` | Raw SQL files used by DAGs |
| `include/configs/` | YAML configs (pipeline registry, connection references) |
| `bootstrap/` | Scripts to create Airflow connections, variables, and pools |
| `tests/` | Automated DAG validation and unit tests |
| `docs/` | Written guides for each pipeline pattern |

## Tech Stack

- **Orchestrator** — Apache Airflow 2.9+
- **Local dev** — Docker Compose
- **Object storage** — MinIO (S3-compatible, self-hosted)
- **Database** — PostgreSQL
- **Message broker** — Redis
- **CI/CD** — GitHub Actions

## Getting Started

> Prerequisites: Docker, Docker Compose, Python 3.11+

```bash
# 1. Clone the repo
git clone <repo-url>
cd data-pipelines

# 2. Copy env template and fill in values
cp .env.example .env

# 3. Start all services
make up

# 4. Initialize Airflow
make init

# 5. Create connections, variables, pools
make bootstrap

# 6. Open Airflow UI
open http://localhost:8080
```

## Pipeline Categories

> Built incrementally — check back as more are added.

- [ ] `01_basics/` — TaskFlow API, scheduling, task dependencies
- [ ] `02_batch/` — simple ETL, incremental load, full refresh
- [ ] `03_self_healing/` — retries, failure callbacks, SLA monitoring
- [ ] `04_sensors/` — file, HTTP, SQL, external task sensors
- [ ] `05_branching/` — conditional routing, short circuit
- [ ] `06_dynamic/` — dynamic task mapping, config-driven DAGs
- [ ] `07_cross_dag/` — TriggerDagRun, Datasets-aware scheduling
- [ ] `08_data_quality/` — SQL checks, Great Expectations
- [ ] `09_ingestion/` — API → MinIO, CSV → Postgres, S3 → Postgres
- [ ] `10_transformations/` — dbt, Spark, Pandas
- [ ] `11_ml_pipelines/` — feature engineering, training, batch inference
- [ ] `12_advanced/` — TaskGroups, XComs, pools, custom timetables
- [ ] `13_cdc/` — Debezium, Postgres logical replication

## Local Dev Commands

```bash
make up           # start all services
make down         # stop all services
make logs         # follow scheduler + webserver logs
make shell        # exec into scheduler container
make test         # run pytest
make lint         # ruff + black check
make fmt          # auto-fix formatting
```
