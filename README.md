# ScheduleIQ AI
**Intelligent Scheduling & Resource Optimization Platform**

A runnable 15-day MVP built with Java 21, Spring Boot microservices, PostgreSQL, Redis, Kafka, Python FastAPI, Google OR-Tools, and React + TypeScript.

## Architecture
- `api-gateway` — Spring Cloud Gateway entry point
- `identity-service` — user/organization-ready identity API (MVP local auth boundary)
- `calendar-service` — events, availability, and bookings
- `scheduling-service` — scheduling orchestration and persistence
- `ai-service` — natural-language extraction + OR-Tools constraint optimization
- `web` — React + TypeScript dashboard
- PostgreSQL — persistent event/schedule data
- Redis — cache/coordination foundation
- Kafka — event broker foundation

The MVP keeps service boundaries and runnable workflows intentionally small. OAuth provider integration, tenant isolation hardening, calendar-provider sync, and production-grade secrets management are deployment extensions, not silently claimed as complete.

## Prerequisites
- Docker Desktop / Docker Engine + Compose
- For local development outside Docker: Java 21, Maven 3.9+, Python 3.11+, Node 20+

## Run everything
```bash
cp .env.example .env
docker compose up --build
```
Open:
- Web: http://localhost:5173
- API Gateway: http://localhost:8080
- AI service: http://localhost:8000/docs
- Scheduling health: http://localhost:8080/actuator/health

## Demo flow
1. Open the dashboard.
2. Add participants, meeting duration, and date window.
3. Click **Find optimal slot**.
4. The scheduling service calls AI service; OR-Tools finds a slot satisfying participant availability and working-hour constraints.
5. Confirm the selected slot to persist the event.

## API
- `POST /api/scheduling/optimize`
- `POST /api/scheduling/confirm`
- `GET /api/scheduling/events`
- `POST /api/calendar/availability`
- `GET /api/calendar/availability/{userId}`
- `GET /api/identity/health`

Example optimize request:
```json
{
  "title": "Backend sprint planning",
  "participants": ["alex", "sam", "taylor"],
  "durationMinutes": 45,
  "windowStart": "2026-12-07T09:00:00",
  "windowEnd": "2026-12-07T17:00:00",
  "workingDayStart": "09:00",
  "workingDayEnd": "17:00",
  "preferredHours": ["10:00", "11:00", "14:00"],
  "timezone": "Asia/Kolkata"
}
```

## Database migrations
SQL migrations live under `infra/postgres/init/`. Docker initializes the database on first volume creation. To re-run from a clean database:
```bash
docker compose down -v
docker compose up --build
```

## Tests
```bash
# Java modules
mvn test

# AI service
cd ai-service
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest

# Frontend
cd ../web
npm install
npm test
```

## 15-day implementation plan
| Day | Outcome |
|---|---|
| 1 | Repo, Compose, service boundaries |
| 2–3 | Calendar schema and APIs |
| 4–5 | Scheduling orchestration |
| 6–7 | OR-Tools solver and constraint tests |
| 8 | AI request parsing |
| 9–10 | React dashboard and API integration |
| 11 | Kafka event publishing foundation |
| 12 | Redis integration foundation |
| 13 | Security, validation, auditability |
| 14 | Integration tests and failure handling |
| 15 | Docker verification, README, deployment |

## Deployment
For a single-host demo, deploy with Docker Compose on an Ubuntu VM:
1. Install Docker Engine and Compose plugin.
2. Clone this repository.
3. Set strong values in `.env` (never commit it).
4. Configure firewall for 80/443 only; keep PostgreSQL, Redis, Kafka, and internal services private.
5. Put Nginx/Caddy in front of `web` and `api-gateway`, configure HTTPS.
6. Run `docker compose up -d --build`.
7. Back up PostgreSQL volumes and configure log/health monitoring.

For AWS, use ECS Fargate (services), RDS PostgreSQL, ElastiCache Redis, MSK or Amazon MQ/Kafka-compatible infrastructure, ECR, and ALB. Store secrets in Secrets Manager. This repository supplies container definitions; AWS networking, IAM, DNS, TLS, and managed-service provisioning must be configured in your account.

## Important limitations
This is a complete runnable MVP foundation, not a claim of audited enterprise readiness. The demo currently exposes a deterministic natural-language parser fallback; a live LLM provider adapter is an extension point and is not bundled as an active provider integration. The optimizer is authoritative for hard constraints; an LLM must never override its feasibility result. Before production, add real SSO/OAuth, tenant-scoped authorization, rate limits, idempotency keys, calendar-provider integrations, distributed tracing, load tests, backups, and security review.

## License
MIT
