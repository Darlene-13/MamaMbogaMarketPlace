import GroupBuyCard from "../components/GroupBuyCard";
import { groupBuys } from "../data/mockData";

export default function GroupBuysPage() {
  return (
    <div className="mx-auto max-w-6xl px-5 py-12">
      <span className="font-mono text-xs font-semibold uppercase tracking-wide text-tomato">
        Group Buys
      </span>
      <h1 className="mt-1 font-display text-3xl font-bold text-ink">
        Bulk buys open near you
      </h1>
      <p className="mt-2 max-w-xl text-ink-soft">
        Join neighbours ordering the same staple to unlock wholesale pricing.
        Once the target is hit before the deadline, the vendor fulfils it as
        one bulk order and splits it between everyone who joined.
      </p>

      <div className="mt-8 grid gap-6 md:grid-cols-3">
        {groupBuys.map((g) => (
          <GroupBuyCard key={g.id} groupBuy={g} />
        ))}
      </div>
    </div>
  );
}
