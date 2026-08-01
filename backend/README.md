# Sokoni (Mama Mboga Marketplace): Backend

FastAPI backend for a hyperlocal marketplace connecting Nairobi's mama
mboga (small-scale vegetable vendors) with buyers nearby, built around
three differentiators most grocery-app clones skip:

- **Hyperlocal discovery**: `GET /api/v1/vendors/nearby?lat=..&lng=..` finds
  open stalls within a radius using the haversine formula (`app/services/geo.py`).
- **Community bulk buying**: `GroupOrder` model + endpoints let a vendor
  offer a wholesale price once enough neighbours commit to a combined
  target quantity before a deadline.
- **USSD ordering**: `POST /api/v1/ussd` is an Africa's Talking webhook so
  buyers without smartphones can browse vendors and order over `*384*7#`
  style dial codes, no app or internet required.

Payments go through M-Pesa STK Push (`app/services/mpesa.py`); SMS/OTP/USSD
go through Africa's Talking (`app/services/sms.py`). Both run in a mocked
mode (logged, not sent) until you add real credentials to `.env`, so the
whole API is testable with zero external accounts.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # defaults work out of the box (SQLite + mocked SMS/M-Pesa)
uvicorn app.main:app --reload
```

Open http://localhost:8000/docs for interactive Swagger docs.

Tables are auto-created on startup (SQLite, zero config). Swap
`DATABASE_URL` in `.env` to a Postgres DSN for production and switch to
Alembic migrations instead of `init_db()`'s `create_all`.

## Auth flow

1. `POST /auth/register`: phone + password + role (`buyer` | `vendor`)
2. An OTP is "sent" via SMS (logged to console in dev mode)
3. `POST /auth/verify-otp`: returns a JWT access token
4. `POST /auth/login` for subsequent sessions

All Kenyan phone formats (`0712345678`, `+254712345678`, `254712345678`)
are normalized to `+254...` automatically.

## Project layout

```
app/
  core/        config, DB session, JWT/password hashing
  models/      SQLAlchemy models (User, Vendor, Product, Order, GroupOrder, Payment, OTP)
  schemas/     Pydantic request/response schemas
  services/    geo (haversine), sms (Africa's Talking), mpesa (Daraja STK Push), otp
  api/v1/      routers: auth, vendors, products, orders, group-orders, ussd
```

## What's next

- Wire `services/mpesa.py`'s `stk_push` into the order-confirmation step and
  handle the Daraja callback to flip `Payment.status`
- Add push/SMS notifications on order status changes
- Move geo search from Python-side haversine to PostGIS `ST_DWithin` once
  vendor volume makes the bounding-box prefilter too slow
- Add vendor rating/review endpoints (fields already exist on `Vendor`)
