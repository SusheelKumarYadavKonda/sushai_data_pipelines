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

---

## First-Time Setup

> Prerequisites: Docker Desktop, Python 3.11+

```bash
# 1. Clone the repo
git clone <repo-url>
cd data-pipelines

# 2. Copy env template — fill in AIRFLOW__CORE__FERNET_KEY
cp .env.example .env
pip install cryptography
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
# paste output into .env as AIRFLOW__CORE__FERNET_KEY=<key>

# 3. Build the custom Airflow image
docker compose build

# 4. Start all services
make up

# 5. Initialize the DB and create admin user (run once)
make init

# 6. Open the UIs
# Airflow → http://localhost:8080  (admin / admin)
# MinIO   → http://localhost:9001  (minioadmin / minioadmin123)
```

---

## DAG Development Workflow

> The `dags/` folder is mounted directly into Airflow as a Docker volume.
> **No restart needed** — Airflow picks up new/changed DAGs automatically every 30 seconds.

```
Step 1 — Make sure the stack is running
  make up

Step 2 — Write your DAG
  Create a .py file anywhere inside dags/
  e.g. dags/02_batch/incremental_load.py

Step 3 — Wait ~30 seconds
  The scheduler scans dags/ every 30s for changes.
  Watch it appear: make logs

Step 4 — Enable and trigger in the UI
  Open http://localhost:8080
  Find your DAG → toggle it ON → click "Trigger DAG"

Step 5 — Watch it run
  Click the DAG → Graph view → click each task to see logs
  Or from terminal: make logs
```

### When do you need to rebuild?

| Change | Rebuild needed? |
|---|---|
| Edit a DAG file | No — volume mount, instant |
| Add a new DAG file | No — picked up in 30s |
| Edit a plugin/operator | No — volume mount, instant |
| Add a Python package to `requirements.txt` | Yes — `docker compose build` |
| Change the `Dockerfile` | Yes — `docker compose build` |

### Test a DAG without triggering a full run

```bash
# Validate DAG loads cleanly (no syntax/import errors)
make shell
airflow dags list
airflow dags show <dag_id>

# Test a single task without running the whole DAG
airflow tasks test <dag_id> <task_id> 2024-01-01

# Run full DAG validation suite locally
make test
```

---

## Service URLs

| Service | URL | Credentials |
|---|---|---|
| Airflow UI | http://localhost:8080 | admin / admin |
| MinIO Console | http://localhost:9001 | minioadmin / minioadmin123 |
| Postgres | localhost:5432 | airflow / airflow |

---

## All Commands

```bash
# Stack
make up              # start core services
make up-warehouse    # start core + data warehouse DB
make up-dbt          # start core + dbt runner
make up-all          # start everything
make down            # stop all services
make restart         # stop + start
make build           # rebuild Docker images
make init            # first-time DB setup + admin user (run once)
make ps              # show container status
make logs            # follow scheduler + webserver logs
make shell           # bash shell inside scheduler container

# Code quality
make lint            # ruff + black check
make fmt             # auto-fix formatting
make test            # run pytest (DAG validation + unit tests)
```

---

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
