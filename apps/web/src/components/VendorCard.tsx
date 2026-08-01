import { Link } from "react-router-dom";
import type { Vendor } from "../types";

export default function VendorCard({ vendor, rotate = 0 }: { vendor: Vendor; rotate?: number }) {
  return (
    <Link
      to={`/vendor/${vendor.id}`}
      style={{ transform: `rotate(${rotate}deg)` }}
      className="group relative block rounded-2xl border-2 border-leaf-900/10 bg-chalk p-5 shadow-[4px_4px_0_0_rgba(22,40,28,0.12)] transition-all hover:-translate-y-1 hover:rotate-0 hover:shadow-[6px_6px_0_0_rgba(22,40,28,0.18)]"
    >
      <div className="flex items-start justify-between">
        <div className="flex h-14 w-14 items-center justify-center rounded-full bg-leaf-800 text-3xl">
          {vendor.photoEmoji}
        </div>
        <span
          className={`flex items-center gap-1.5 rounded-full px-2.5 py-1 text-xs font-semibold ${
            vendor.isOpen ? "bg-leaf-500/15 text-leaf-700" : "bg-ink-soft/10 text-ink-soft"
          }`}
        >
          <span
            className={`h-1.5 w-1.5 rounded-full ${vendor.isOpen ? "bg-leaf-500" : "bg-ink-soft/50"}`}
          />
          {vendor.isOpen ? "Open now" : "Closed"}
        </span>
      </div>

      <h3 className="mt-3 font-display text-lg font-semibold text-ink">{vendor.businessName}</h3>
      <p className="text-sm text-ink-soft">{vendor.areaName}</p>

      <div className="mt-3 flex flex-wrap gap-1.5">
        {vendor.specialties.map((s) => (
          <span
            key={s}
            className="rounded-full bg-leaf-500/10 px-2 py-0.5 text-xs font-medium text-leaf-700"
          >
            {s}
          </span>
        ))}
      </div>

      <div className="mt-4 flex items-center justify-between border-t border-dashed border-ink/10 pt-3 font-mono text-xs">
        <span className="font-semibold text-tomato">{vendor.distanceKm} km away</span>
        <span className="text-ink-soft">
          ★ {vendor.rating} <span className="text-ink-soft/60">({vendor.ratingCount})</span>
        </span>
      </div>
    </Link>
  );
}
