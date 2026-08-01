import type { GroupBuy } from "../types";

function timeLeftLabel(deadline: string): string {
  const ms = new Date(deadline).getTime() - Date.now();
  if (ms <= 0) return "Closed";
  const hours = Math.floor(ms / (1000 * 60 * 60));
  if (hours < 1) return "Less than 1 hour left";
  if (hours < 24) return `${hours} hours left`;
  return `${Math.round(hours / 24)} days left`;
}

export default function GroupBuyCard({ groupBuy }: { groupBuy: GroupBuy }) {
  const pct = Math.min(100, Math.round((groupBuy.currentQuantity / groupBuy.targetQuantity) * 100));
  const savingsPct = Math.round(((groupBuy.normalPrice - groupBuy.bulkPrice) / groupBuy.normalPrice) * 100);

  return (
    <div className="receipt-edge rounded-lg bg-chalk px-5 pb-6 pt-5 shadow-md">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2">
          <span className="text-2xl">{groupBuy.emoji}</span>
          <div>
            <h3 className="font-display font-semibold leading-tight text-ink">
              {groupBuy.productName}
            </h3>
            <p className="text-xs text-ink-soft">{groupBuy.vendorName}</p>
          </div>
        </div>
        <span className="rounded-full bg-tomato/10 px-2.5 py-1 text-xs font-bold text-tomato">
          -{savingsPct}%
        </span>
      </div>

      {/* "filling sack" progress bar */}
      <div className="mt-4">
        <div className="h-3 w-full overflow-hidden rounded-full bg-leaf-900/10">
          <div
            className="h-full rounded-full bg-gradient-to-r from-leaf-600 to-leaf-500 transition-all"
            style={{ width: `${pct}%` }}
          />
        </div>
        <div className="mt-1.5 flex items-center justify-between font-mono text-xs text-ink-soft">
          <span>
            {groupBuy.currentQuantity}/{groupBuy.targetQuantity} {groupBuy.unit} · {groupBuy.participantCount} neighbours
          </span>
          <span>{pct}%</span>
        </div>
      </div>

      <div className="mt-4 flex items-center justify-between">
        <div className="font-mono">
          <span className="text-ink-soft/60 line-through">KES {groupBuy.normalPrice}</span>{" "}
          <span className="font-bold text-leaf-700">KES {groupBuy.bulkPrice}</span>
          <span className="text-ink-soft">/{groupBuy.unit}</span>
        </div>
        <span className="text-xs font-medium text-tomato">{timeLeftLabel(groupBuy.deadline)}</span>
      </div>

      <button className="mt-4 w-full rounded-lg bg-leaf-800 py-2.5 text-sm font-semibold text-chalk transition-colors hover:bg-leaf-700">
        Join Group Buy ({groupBuy.unit === "kg" ? "kg" : groupBuy.unit})
      </button>
    </div>
  );
}
