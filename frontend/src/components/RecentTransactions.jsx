
const transactions = [
  {
    name: "Ramesh Kumar",
    type: "Loan Disbursement",
    amount: "₹50,000",
    status: "Approved",
  },
  {
    name: "Lakshmi Devi",
    type: "EMI Payment",
    amount: "₹2,500",
    status: "Paid",
  },
  {
    name: "Suresh Babu",
    type: "Loan Application",
    amount: "₹75,000",
    status: "Pending",
  },
];

function RecentTransactions() {
  return (
    <div className="transactions-card">
      <h3>Recent Transactions</h3>

      <table>
        <thead>
          <tr>
            <th>Customer</th>
            <th>Transaction</th>
            <th>Amount</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody>
          {transactions.map((transaction, index) => (
            <tr key={index}>
              <td>{transaction.name}</td>
              <td>{transaction.type}</td>
              <td>{transaction.amount}</td>
              <td>
                <span className={`status ${transaction.status.toLowerCase()}`}>
                  {transaction.status}
                </span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default RecentTransactions;
