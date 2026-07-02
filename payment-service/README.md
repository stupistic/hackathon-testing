# payment-service

## Start

```bash
docker compose up --build
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | / | Service info |
| GET | /health | DB + Redis status |
| GET | /metrics | Fake CPU/memory/request metrics |
| GET | /products | Product list (Redis-cached) |
| POST | /payment | Create a payment |
| GET | /users | User list |

## URLs

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
