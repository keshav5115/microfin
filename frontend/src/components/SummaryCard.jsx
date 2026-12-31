
function SummaryCard({ title, value, change, icon: Icon, color }) {
  return (
    <div className="summary-card">
      <div className="summary-card-top">
        <span>{title}</span>
        <div className={`summary-icon ${color}`}>
          <Icon size={21} />
        </div>
      </div>

      <h2>{value}</h2>
      <p className="summary-change">{change}</p>
    </div>
  );
}

export default SummaryCard;
