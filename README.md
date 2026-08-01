# Mama Mboga Marketplace

A local-first produce marketplace connecting Kenyan households with trusted mama mbogas.

```text
apps/
  web/       React + TypeScript storefront (Vite)
  mobile/    React Native app (Expo)
  api/       Reserved boundary for the future FastAPI service
backend/
  app/       FastAPI application (api/v1, core, models, schemas, services)
```

The clients are deliberately independent and own their components, styling, and mock data.

## Run locally

Requires Node.js 20+ and npm 10+.

```bash
npm install
npm run dev:web
npm run dev:mobile
```

Use `npm run build:web` and `npm run typecheck` for validation. See
[`apps/api/README.md`](apps/api/README.md) for the proposed backend contract.

## Run the API

```bash
cd backend
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The web client reads `VITE_API_URL` (default `http://localhost:8000/api/v1`) and the mobile
client reads `EXPO_PUBLIC_API_URL`. Both call the same versioned endpoints: products,
nearby vendors, authentication, and orders. When the API is offline, the web storefront
keeps its local market catalog available so design work and browsing do not stop.
