import { useState } from "react";

export default function AuthPage() {
  const [mode, setMode] = useState<"login" | "register">("login");

  return (
    <div className="mx-auto max-w-sm px-5 py-16">
      <div className="rounded-2xl border-2 border-leaf-900/10 bg-chalk p-6">
        <div className="mb-6 flex rounded-full bg-leaf-900/5 p-1">
          <button
            onClick={() => setMode("login")}
            className={`flex-1 rounded-full py-2 text-sm font-semibold transition-colors ${
              mode === "login" ? "bg-leaf-800 text-chalk" : "text-ink-soft"
            }`}
          >
            Log in
          </button>
          <button
            onClick={() => setMode("register")}
            className={`flex-1 rounded-full py-2 text-sm font-semibold transition-colors ${
              mode === "register" ? "bg-leaf-800 text-chalk" : "text-ink-soft"
            }`}
          >
            Register
          </button>
        </div>

        <form className="space-y-4" onSubmit={(e) => e.preventDefault()}>
          {mode === "register" && (
            <div>
              <label className="text-sm font-medium text-ink">Your name</label>
              <input className="mt-1 w-full rounded-lg border border-ink/15 bg-white px-3 py-2 text-sm focus:outline-none" placeholder="Full name" />
            </div>
          )}
          <div>
            <label className="text-sm font-medium text-ink">Phone number</label>
            <input className="mt-1 w-full rounded-lg border border-ink/15 bg-white px-3 py-2 text-sm focus:outline-none" placeholder="07XX XXX XXX" />
          </div>
          <div>
            <label className="text-sm font-medium text-ink">Password</label>
            <input type="password" className="mt-1 w-full rounded-lg border border-ink/15 bg-white px-3 py-2 text-sm focus:outline-none" placeholder="••••••••" />
          </div>
          <button className="w-full rounded-lg bg-leaf-800 py-2.5 font-semibold text-chalk hover:bg-leaf-700">
            {mode === "login" ? "Log in →" : "Send OTP →"}
          </button>
        </form>
      </div>
    </div>
  );
}
