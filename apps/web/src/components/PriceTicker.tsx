import type { TickerItem } from "../types";

const TrendGlyph = ({ trend }: { trend: TickerItem["trend"] }) => {
  if (trend === "up") return <span className="text-tomato">▲</span>;
  if (trend === "down") return <span className="text-leaf-500">▼</span>;
  return <span className="text-ink-soft/50">■</span>;
};

export default function PriceTicker({ items }: { items: TickerItem[] }) {
  // Duplicate the list so the CSS marquee loops seamlessly.
  const loop = [...items, ...items];

  return (
    <div
      className="relative w-full overflow-hidden border-y-2 border-leaf-900 bg-leaf-800 py-2.5"
      role="marquee"
      aria-label="Today's produce prices across nearby vendors"
    >
      <div className="flex w-max animate-ticker gap-8 whitespace-nowrap font-mono text-sm text-chalk">
        {loop.map((item, i) => (
          <span key={i} className="flex items-center gap-2">
            <span className="text-maize">TODAY'S PRICE ·</span>
            <span className="font-medium">{item.name}</span>
            <span className="text-chalk/70">
              KES {item.price}/{item.unit}
            </span>
            <TrendGlyph trend={item.trend} />
          </span>
        ))}
      </div>
    </div>
  );
}
