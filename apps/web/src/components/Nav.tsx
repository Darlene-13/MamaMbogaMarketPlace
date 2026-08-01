import { Link, NavLink } from "react-router-dom";

const navLink = ({ isActive }: { isActive: boolean }) =>
  `text-sm font-medium transition-colors ${
    isActive ? "text-maize" : "text-chalk/80 hover:text-chalk"
  }`;

export default function Nav() {
  return (
    <header className="sticky top-0 z-40 bg-leaf-900/95 backdrop-blur">
      <nav className="mx-auto flex max-w-6xl items-center justify-between px-5 py-4">
        <Link to="/" className="flex items-center gap-2">
          <span className="text-2xl">🧺</span>
          <span className="font-display text-xl font-bold tracking-tight text-chalk">
            The Market
          </span>
        </Link>

        <div className="hidden items-center gap-7 md:flex">
          <NavLink to="/" end className={navLink}>
            Home
          </NavLink>
          <NavLink to="/group-buys" className={navLink}>
            Group Buys
          </NavLink>
          <NavLink to="/sell" className={navLink}>
            Sell on the Market
          </NavLink>
        </div>

        <div className="flex items-center gap-3">
          <span className="hidden rounded-full bg-leaf-700 px-3 py-1 text-xs font-medium text-chalk/90 sm:inline-block">
            📍 Kawangware, Nairobi
          </span>
          <Link
            to="/auth"
            className="rounded-full bg-maize px-4 py-1.5 text-sm font-semibold text-leaf-900 transition-transform hover:-translate-y-0.5"
          >
            Log in
          </Link>
        </div>
      </nav>
    </header>
  );
}
