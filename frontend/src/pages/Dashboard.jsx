
import {
  Users,
  Wallet,
  IndianRupee,
  AlertCircle,
} from "lucide-react";

import Header from "../components/Header";
import SummaryCard from "../components/SummaryCard";
import RecentTransactions from "../components/RecentTransactions";

function Dashboard() {
  return (
    <main className="main-content">
      <Header />

      <section className="summary-grid">
        <SummaryCard
          title="Total Customers"
          value="1,250"
          change="+8.2% this month"
          icon={Users}
          color="blue"
        />

        <SummaryCard
          title="Active Loans"
          value="₹45.8 L"
          change="325 active accounts"
          icon={Wallet}
          color="green"
        />

        <SummaryCard
          title="Collections Today"
          value="₹82,500"
          change="68 payments received"
          icon={IndianRupee}
          color="orange"
        />

        <SummaryCard
          title="Overdue Amount"
          value="₹2.35 L"
          change="42 overdue accounts"
          icon={AlertCircle}
          color="red"
        />
      </section>

      <section className="portfolio-card">
        <h3>Loan Portfolio Overview</h3>

        <div className="portfolio-details">
          <div>
            <span>Total Disbursed</span>
            <h2>₹58.5 L</h2>
          </div>

          <div>
            <span>Outstanding Principal</span>
            <h2>₹45.8 L</h2>
          </div>

          <div>
            <span>Repaid Principal</span>
            <h2>₹12.7 L</h2>
          </div>
        </div>
      </section>

      <RecentTransactions />
    </main>
  );
}

export default Dashboard;
