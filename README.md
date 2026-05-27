# argent ACPE

**A Company Proving Everything**  
Domain focus: trust systems and verifiable proof workflows.

## Development environment (v0)

This repository now includes a lightweight Python/FastAPI development
environment so the team can start building core services quickly.

## Project structure

```text
.
├── app/
│   ├── config.py
│   └── main.py
├── tests/
│   └── test_health.py
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── Makefile
└── pyproject.toml
```

## Quick start (local Python)

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   make install
   ```

3. Create local environment file:

   ```bash
   cp .env.example .env
   ```

4. Start the API:

   ```bash
   make run
   ```

5. Open:
   - API root: <http://localhost:8000/>
   - Swagger UI: <http://localhost:8000/docs>

## Quick start (Docker)

```bash
cp .env.example .env
docker compose up --build
```

## Quality checks

```bash
make lint
make test
```

## Initial API endpoints

- `GET /health` - service health check
- `GET /` - company profile and runtime metadata
