## Customer Pipeline

Small pipeline to ingest customer data from `mock-server` into `pipeline-service`, then store it in PostgreSQL.

## Services

- `mock-server` (Flask): serves mock customer data on port `5000`
- `pipeline-service` (FastAPI): ingestion + customer query endpoints on port `8000`
- `postgres` (PostgreSQL 15): main database

## Run the Project

Start all services:

```bash
docker compose up --build -d
```

Check container status:

```bash
docker compose ps
```

Stop all services:

```bash
docker compose down
```

## Main API Endpoints

Trigger ingestion from mock API to database:

```bash
curl -X POST http://localhost:8000/api/ingest
```

Get customer list from pipeline-service:

```bash
curl "http://localhost:8000/api/customers?page=1&limit=10"
```

Get customer by ID:

```bash
curl "http://localhost:8000/api/customers/CUST001"
```

## PostgreSQL Access

### 1) From inside the container (no local client required)

Open `psql`:

```bash
docker compose exec postgres psql -U postgres -d customer_db
```

Quick commands inside `psql`:

```sql
\dt
SELECT * FROM customers LIMIT 10;
```

Exit:

```sql
\q
```

### 2) From host / external client (DBeaver, TablePlus, local psql)

Postgres is exposed to host via port `5433` (mapping `5433:5432`).

Connection settings:

- Host: `localhost`
- Port: `5433`
- Database: `customer_db`
- Username: `postgres`
- Password: `password`

Test connection from host:

```bash
PGPASSWORD=password psql -h localhost -p 5433 -U postgres -d customer_db -c "SELECT count(*) FROM customers;"
```

## Quick Troubleshooting

- If data is not available in `pipeline-service` yet, run ingestion first:

```bash
curl -X POST http://localhost:8000/api/ingest
```

- Check service logs:

```bash
docker compose logs -f pipeline-service
docker compose logs -f mock-server
docker compose logs -f postgres
```
