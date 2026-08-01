import { useMemo, useState } from "react";
import { useParams } from "react-router-dom";
import { products, vendors } from "../data/mockData";

export default function VendorPage() {
  const { id } = useParams();
  const vendor = vendors.find((v) => v.id === id);
  const vendorProducts = useMemo(() => products.filter((p) => p.vendorId === id), [id]);
  const [cart, setCart] = useState<Record<string, number>>({});

  if (!vendor) {
    return (
      <div className="mx-auto max-w-2xl px-5 py-24 text-center">
        <p className="font-display text-xl text-ink">That stall could not be found.</p>
      </div>
    );
  }

  const addToCart = (productId: string) =>
    setCart((c) => ({ ...c, [productId]: (c[productId] ?? 0) + 1 }));

  const totalItems = Object.values(cart).reduce((a, b) => a + b, 0);
  const totalKes = vendorProducts.reduce(
    (sum, p) => sum + (cart[p.id] ?? 0) * p.pricePerUnit,
    0
  );

  return (
    <div className="mx-auto max-w-4xl px-5 py-10 pb-28">
      <div className="flex items-center gap-4 rounded-2xl bg-leaf-900 px-6 py-6 text-chalk">
        <div className="flex h-16 w-16 items-center justify-center rounded-full bg-leaf-700 text-4xl">
          {vendor.photoEmoji}
        </div>
        <div>
          <h1 className="font-display text-2xl font-bold">{vendor.businessName}</h1>
          <p className="text-chalk/70">{vendor.areaName} · {vendor.distanceKm} km away</p>
          <p className="mt-1 font-mono text-sm text-maize">
            ★ {vendor.rating} ({vendor.ratingCount} reviews)
          </p>
        </div>
      </div>

      <h2 className="mb-4 mt-8 font-display text-xl font-bold text-ink">Products</h2>
      <div className="grid gap-4 sm:grid-cols-2">
        {vendorProducts.map((p) => (
          <div
            key={p.id}
            className="flex items-center justify-between rounded-xl border-2 border-dashed border-leaf-900/15 bg-chalk px-4 py-3"
          >
            <div className="flex items-center gap-3">
              <span className="text-2xl">{p.emoji}</span>
              <div>
                <p className="font-medium text-ink">{p.name}</p>
                <p className="font-mono text-sm text-ink-soft">
                  KES {p.pricePerUnit}/{p.unit} · {p.quantityAvailable} available
                </p>
              </div>
            </div>
            <button
              onClick={() => addToCart(p.id)}
              className="rounded-full bg-leaf-700 px-4 py-1.5 text-sm font-semibold text-chalk hover:bg-leaf-600"
            >
              {cart[p.id] ? `+${cart[p.id]}` : "Add"}
            </button>
          </div>
        ))}
        {vendorProducts.length === 0 && (
          <p className="text-ink-soft">No products have been added yet.</p>
        )}
      </div>

      {totalItems > 0 && (
        <div className="fixed inset-x-0 bottom-0 z-30 border-t-2 border-leaf-900 bg-chalk px-5 py-4 shadow-[0_-4px_16px_rgba(0,0,0,0.08)]">
          <div className="mx-auto flex max-w-4xl items-center justify-between">
            <span className="font-mono text-sm text-ink-soft">
              {totalItems} item{totalItems > 1 ? "s" : ""} · KES {totalKes}
            </span>
            <button className="rounded-full bg-tomato px-6 py-2.5 font-semibold text-chalk hover:bg-tomato-dark">
              Continue with Order →
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
