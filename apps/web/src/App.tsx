import { Route, Routes, useLocation } from "react-router-dom";
import Nav from "./components/Nav";
import HomePage from "./pages/HomePage";
import VendorPage from "./pages/VendorPage";
import GroupBuysPage from "./pages/GroupBuysPage";
import SellPage from "./pages/SellPage";
import AuthPage from "./pages/AuthPage";

export default function App() {
  const location = useLocation();
  const isAuthPage = location.pathname === "/auth";

  return (
    <div className="min-h-screen bg-paper">
      <Nav />
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/vendor/:id" element={<VendorPage />} />
        <Route path="/group-buys" element={<GroupBuysPage />} />
        <Route path="/sell" element={<SellPage />} />
        <Route path="/auth" element={<AuthPage />} />
      </Routes>
      {!isAuthPage && (
        <footer className="border-t border-ink/10 bg-leaf-900 px-5 py-8 text-center text-sm text-chalk/50">
          The Market: build your market online. Built for Nairobi's local produce vendors.
        </footer>
      )}
    </div>
  );
}
