# FastAPI boundary

Reserved for the backend; no frontend code belongs here. Suggested structure:

```text
app/api/v1/       # auth, produce, vendors, orders, delivery routers
app/core/         # settings, security, database
app/models/       # SQLAlchemy models
app/schemas/      # Pydantic contracts
app/services/     # business rules and integrations
tests/
```

Initial contract: `GET /produce`, `GET /vendors`, `POST /orders`,
`GET /orders/{id}`, plus token-based customer/vendor authentication. Both clients should
read the API base URL from environment configuration.
