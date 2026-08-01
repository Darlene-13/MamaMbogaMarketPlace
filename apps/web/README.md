# Sokoni: Web Frontend

React + TypeScript (Vite) web client for the Sokoni mama mboga marketplace.

## Design direction

Not a generic e-commerce template. The identity comes from the sokoni
(market) itself:

- **"Bei za Leo" live price ticker**: a scrolling marquee of today's
  produce prices, styled after how prices actually move in a real market
  (`src/components/PriceTicker.tsx`). This is the page's signature element.
- **Stall cards, not product cards**: vendor cards sit at slight angles
  like produce laid out on a table, not a uniform grid.
- **Receipt-edge cards** for group-buy tickets (torn-paper mask via CSS).
- **Kiswahili/Sheng copy throughout** ("Karibu", "Bei ya Leo", "Jiunge na
  Ununuzi"): the actual language of the market, not translated-then-back
  marketing copy.
- Palette: sukuma-leaf green, ripe-tomato red, maize yellow, chalkboard
  paper, deliberately not the cream+terracotta-serif look common in
  AI-generated sites.
- Type: **Baloo 2** (chunky, rounded, with signage/chalkboard energy) for
  headings, **Inter** for body, **IBM Plex Mono** for prices/data.

## Quick start

```bash
npm install
npm run dev
```

Runs at http://localhost:5173.

## Connecting to the backend

Pages currently render from `src/data/mockData.ts` so the UI works
standalone without the API running. To wire it up for real:

1. Create a `.env` file and set `VITE_API_BASE_URL` (defaults to
   `http://localhost:8000/api/v1`, matching the FastAPI backend's default port)
2. Replace mock-data imports in each page with calls through
   `src/api/client.ts`, e.g.:

```ts
import { apiGet } from "../api/client";
import type { Vendor } from "../types";

const vendors = await apiGet<Vendor[]>(`/vendors/nearby?lat=${lat}&lng=${lng}`);
```

3. On login/register success, call `setAuthToken(token)` from
   `src/api/client.ts` so subsequent requests are authenticated.

## Structure

```
src/
  components/   PriceTicker, Nav, VendorCard, GroupBuyCard
  pages/        HomePage, VendorPage, GroupBuysPage, SellPage, AuthPage
  data/         mockData.ts: sample Nairobi vendors/products/group buys
  api/          client.ts: fetch wrapper for the FastAPI backend
  types.ts      shared TS types mirroring backend schemas
```

## Going to mobile

Since the plan is to bring this to mobile next: the type definitions
(`types.ts`), API client shape, and business logic (cart totals, group-buy
progress, order lifecycle) are framework-agnostic and were written so
they port directly, whether you land on React Native (recommended, for
shared logic with this codebase) or Ionic/Angular. Only the JSX/view layer
needs to be rebuilt per platform.
