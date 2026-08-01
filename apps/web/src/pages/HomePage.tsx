import { motion } from "framer-motion";
import PriceTicker from "../components/PriceTicker";
import VendorCard from "../components/VendorCard";
import GroupBuyCard from "../components/GroupBuyCard";
import { groupBuys, tickerItems, vendors } from "../data/mockData";
import { Link } from "react-router-dom";

const orderStages = [
  { stage: "Order placed", detail: "You place the order and the vendor is notified instantly" },
  { stage: "Confirmed", detail: "Vendor confirms stock and price" },
  { stage: "Being prepared", detail: "Your produce is picked and packed fresh" },
  { stage: "Ready", detail: "Pickup or delivery, pay via M-Pesa or cash" },
];

export default function HomePage() {
  return (
    <div>
      {/* HERO */}
      <section className="relative overflow-hidden bg-leaf-900">
        <div className="pointer-events-none absolute -right-24 -top-24 h-96 w-96 rounded-full bg-leaf-700/40 blur-3xl" />
        <div className="pointer-events-none absolute -left-16 bottom-0 h-72 w-72 rounded-full bg-maize/10 blur-3xl" />

        <div className="relative mx-auto grid max-w-6xl gap-10 px-5 py-16 md:grid-cols-2 md:py-24">
          <motion.div
            initial={{ opacity: 0, y: 16 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <span className="inline-block rounded-full bg-maize/15 px-3 py-1 font-mono text-xs font-semibold text-maize">
              MARKET TODAY · 47 stalls open near you
            </span>
            <h1 className="mt-4 font-display text-4xl font-bold leading-[1.05] text-chalk md:text-5xl">
              Fresh vegetables,
              <br />
              at your doorstep.
            </h1>
            <p className="mt-4 max-w-md text-lg text-chalk/75">
              Order fresh vegetables straight from your neighbourhood produce
              vendor, or team up with neighbours for wholesale prices on the
              essentials.
            </p>

            <div className="mt-7 flex flex-col gap-3 sm:flex-row">
              <div className="flex flex-1 items-center gap-2 rounded-xl bg-chalk px-4 py-3 shadow-lg">
                <span className="text-lg">📍</span>
                <input
                  className="w-full bg-transparent text-sm text-ink placeholder:text-ink-soft/50 focus:outline-none"
                  placeholder="Your estate or area..."
                />
              </div>
              <button className="rounded-xl bg-maize px-6 py-3 text-sm font-bold text-leaf-900 transition-transform hover:-translate-y-0.5">
                Search the Market →
              </button>
            </div>

            <p className="mt-3 text-xs text-chalk/50">
              No app yet? Dial <span className="font-mono text-chalk/70">*384*7#</span> to order via USSD. No smartphone needed.
            </p>
          </motion.div>

          {/* stacked stall preview cards, angled like items on a table */}
          <motion.div
            initial={{ opacity: 0, scale: 0.96 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.6, delay: 0.15 }}
            className="relative hidden min-h-[320px] md:block"
          >
            <div className="absolute right-6 top-2 w-64">
              <VendorCard vendor={vendors[0]} rotate={-4} />
            </div>
            <div className="absolute left-2 top-24 w-64">
              <VendorCard vendor={vendors[3]} rotate={3} />
            </div>
          </motion.div>
        </div>
      </section>

      {/* SIGNATURE: live price ticker */}
      <PriceTicker items={tickerItems} />

      {/* NEARBY VENDORS */}
      <section className="mx-auto max-w-6xl px-5 py-16">
        <div className="mb-7 flex items-end justify-between">
          <div>
            <span className="font-mono text-xs font-semibold uppercase tracking-wide text-tomato">
              Welcome to the Market
            </span>
            <h2 className="mt-1 font-display text-2xl font-bold text-ink md:text-3xl">
              Vendors near you
            </h2>
          </div>
          <span className="hidden font-mono text-sm text-ink-soft sm:block">
            {vendors.length} stalls within 3km
          </span>
        </div>

        <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
          {vendors.map((v, i) => (
            <VendorCard key={v.id} vendor={v} rotate={i % 2 === 0 ? -1.5 : 1.5} />
          ))}
        </div>
      </section>

      {/* GROUP BUY SPOTLIGHT */}
      <section className="bg-leaf-900/[0.03] py-16">
        <div className="mx-auto max-w-6xl px-5">
          <div className="mb-7 flex items-end justify-between">
            <div>
              <span className="font-mono text-xs font-semibold uppercase tracking-wide text-tomato">
                Group Buys
              </span>
              <h2 className="mt-1 font-display text-2xl font-bold text-ink md:text-3xl">
                Buy wholesale with your neighbours
              </h2>
            </div>
            <Link
              to="/group-buys"
              className="hidden font-medium text-leaf-700 hover:underline sm:block"
            >
              View all →
            </Link>
          </div>

          <div className="grid gap-6 md:grid-cols-3">
            {groupBuys.map((g) => (
              <GroupBuyCard key={g.id} groupBuy={g} />
            ))}
          </div>
        </div>
      </section>

      {/* ORDER LIFECYCLE: numbered because it IS a real sequence of order states */}
      <section className="mx-auto max-w-6xl px-5 py-16">
        <h2 className="mb-8 font-display text-2xl font-bold text-ink md:text-3xl">
          How your order works
        </h2>
        <div className="grid gap-6 md:grid-cols-4">
          {orderStages.map((s, i) => (
            <div key={s.stage} className="relative pl-2">
              <span className="font-mono text-4xl font-bold text-leaf-500/25">
                {String(i + 1).padStart(2, "0")}
              </span>
              <h3 className="mt-1 font-display font-semibold text-ink">{s.stage}</h3>
              <p className="mt-1 text-sm text-ink-soft">{s.detail}</p>
            </div>
          ))}
        </div>
      </section>

      {/* VENDOR CTA */}
      <section className="mx-auto max-w-6xl px-5 pb-20">
        <div className="rounded-3xl bg-leaf-800 px-8 py-12 text-center">
          <h2 className="font-display text-2xl font-bold text-chalk md:text-3xl">
            Run a produce business? Sell on the Market.
          </h2>
          <p className="mx-auto mt-3 max-w-lg text-chalk/70">
            List your stock, reach buyers within your estate, and get paid via
            M-Pesa. No smartphone required to get started.
          </p>
          <Link
            to="/sell"
            className="mt-6 inline-block rounded-full bg-maize px-7 py-3 font-bold text-leaf-900 transition-transform hover:-translate-y-0.5"
          >
            Start Selling →
          </Link>
        </div>
      </section>
    </div>
  );
}
