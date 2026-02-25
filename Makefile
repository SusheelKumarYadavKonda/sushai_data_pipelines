.PHONY: up down restart build init shell logs lint fmt test ps clean

# ── Docker Compose ────────────────────────────────────────────────────────────

up:            ## Start core services (airflow + postgres + redis + minio)
	docker compose up -d

up-warehouse:  ## Start core + data warehouse Postgres (port 5433)
	docker compose --profile warehouse up -d

up-dbt:        ## Start core + dbt runner container
	docker compose --profile dbt up -d

up-all:        ## Start everything (all profiles)
	docker compose --profile warehouse --profile dbt up -d

down:          ## Stop all services (all profiles)
	docker compose --profile warehouse --profile dbt down

restart:       ## Stop then start core services
	docker compose down && docker compose up -d

build:         ## Build all Docker images (airflow + dbt)
	docker compose --profile dbt build

init:      ## Run one-time Airflow DB setup and admin user creation
	docker compose run --rm airflow-init

ps:        ## Show status of all running containers
	docker compose ps

logs:      ## Follow logs from scheduler and webserver
	docker compose logs -f airflow-scheduler airflow-webserver

shell:     ## Open a bash shell inside the scheduler container
	docker compose exec airflow-scheduler bash

# ── Code Quality ──────────────────────────────────────────────────────────────

lint:      ## Check code with ruff and black (no auto-fix)
	ruff check . && black --check .

fmt:       ## Auto-fix formatting with ruff, black, and isort
	ruff check --fix . && black . && isort .

# ── Testing ───────────────────────────────────────────────────────────────────

test:      ## Run the full test suite
	pytest tests/ -v

# ── Cleanup ───────────────────────────────────────────────────────────────────

clean:     ## WARNING: removes all containers, volumes, and local DB data
	docker compose down --volumes --remove-orphans
