import { useEffect, useState } from "react";
import { Users, Wallet, IndianRupee, AlertCircle } from "lucide-react";

import Header from "../components/Header";
import SummaryCard from "../components/SummaryCard";
import RecentTransactions from "../components/RecentTransactions";

const API = `${import.meta.env.VITE_API_URL ?? "http://localhost:8000"}/api/v1/dashboard/summary`;

const rupees = new Intl.NumberFormat("en-IN", {
  style: "currency",
  currency: "INR",
  maximumFractionDigits: 2,
});

function Dashboard() {
  const [data, setData] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch(API)
      .then((res) => {
        if (!res.ok) throw new Error();
        return res.json();
      })
      .then(setData)
      .catch(() => setError("Couldn't load the dashboard. Check the backend."));
  }, []);

  const money = (value) => (data ? rupees.format(value) : "…");
  const count = (value) => (data ? value.toLocaleString("en-IN") : "…");

  return (
    <main className="main-content">
      <Header />
      {error && <p role="alert">{error}</p>}

      <section className="summary-grid">
        <SummaryCard title="Total Customers" value={count(data?.total_customers)}
          change="Registered customers" icon={Users} color="blue" />
        <SummaryCard title="Active Loans" value={count(data?.active_loans)}
          change="Open loan accounts" icon={Wallet} color="green" />
        <SummaryCard title="Collections Today" value={money(data?.collections_today)}
          change="Payments received today" icon={IndianRupee} color="orange" />
        <SummaryCard title="Overdue Amount" value={money(data?.overdue_amount)}
          change="Past due instalments" icon={AlertCircle} color="red" />
      </section>

      <section className="portfolio-card">
        <h3>Loan Portfolio Overview</h3>
        <div className="portfolio-details">
          <div>
            <span>Total Disbursed</span>
            <h2>{money(data?.total_disbursed)}</h2>
          </div>
          <div>
            <span>Outstanding Principal</span>
            <h2>{money(data?.outstanding_amount)}</h2>
          </div>
          <div>
            <span>Repaid Principal</span>
            <h2>{money(data?.repaid_principal)}</h2>
          </div>
        </div>
      </section>

      <RecentTransactions />
    </main>
  );
}

export default Dashboard;