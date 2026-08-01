import { useState } from "react";

export default function SellPage() {
  const [step, setStep] = useState(1);

  return (
    <div className="mx-auto max-w-xl px-5 py-12">
      <span className="font-mono text-xs font-semibold uppercase tracking-wide text-tomato">
        Sell on the Market
      </span>
      <h1 className="mt-1 font-display text-3xl font-bold text-ink">
        Open your stall online
      </h1>
      <p className="mt-2 text-ink-soft">
        Takes about 2 minutes. You'll be listed to buyers within your area as
        soon as you add your first products.
      </p>

      <div className="mt-8 rounded-2xl border-2 border-leaf-900/10 bg-chalk p-6">
        {step === 1 && (
          <div className="space-y-4">
            <div>
              <label className="text-sm font-medium text-ink">Business name</label>
              <input
                className="mt-1 w-full rounded-lg border border-ink/15 bg-white px-3 py-2 text-sm focus:outline-none"
                placeholder="e.g. Mama Njeri Greens"
              />
            </div>
            <div>
              <label className="text-sm font-medium text-ink">Phone number (M-Pesa)</label>
              <input
                className="mt-1 w-full rounded-lg border border-ink/15 bg-white px-3 py-2 text-sm focus:outline-none"
                placeholder="07XX XXX XXX"
              />
            </div>
            <div>
              <label className="text-sm font-medium text-ink">Area or estate</label>
              <input
                className="mt-1 w-full rounded-lg border border-ink/15 bg-white px-3 py-2 text-sm focus:outline-none"
                placeholder="e.g. Kawangware"
              />
            </div>
            <button
              onClick={() => setStep(2)}
              className="w-full rounded-lg bg-leaf-800 py-2.5 font-semibold text-chalk hover:bg-leaf-700"
            >
              Continue →
            </button>
          </div>
        )}

        {step === 2 && (
          <div className="space-y-3 text-center">
            <span className="text-4xl">✅</span>
            <h2 className="font-display text-xl font-bold text-ink">Welcome to the Market!</h2>
            <p className="text-sm text-ink-soft">
              Your stall is set up. Next, add your first products so buyers
              nearby can start ordering.
            </p>
            <button className="mt-2 rounded-full bg-maize px-6 py-2.5 font-bold text-leaf-900">
              Add Products →
            </button>
          </div>
        )}
      </div>

      <p className="mt-4 text-center text-xs text-ink-soft">
        No smartphone? You can also register by dialling{" "}
        <span className="font-mono">*384*7#</span> and choosing "Sell".
      </p>
    </div>
  );
}
