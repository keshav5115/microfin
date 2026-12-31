
import {
  LayoutDashboard,
  Users,
  UsersRound,
  HandCoins,
  Wallet,
  Receipt,
  BarChart3,
  Settings,
  LogOut,
} from "lucide-react";

const menuItems = [
  { name: "Dashboard", icon: LayoutDashboard },
  { name: "Customers", icon: Users },
  { name: "Groups", icon: UsersRound },
  { name: "Loans", icon: HandCoins },
  { name: "Disbursements", icon: Wallet },
  { name: "Collections", icon: Receipt },
  { name: "Reports", icon: BarChart3 },
];

function Sidebar({ page, onSelect }) {
  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <div className="brand-icon">M</div>
        <div>
          <h2>MicroFin</h2>
          <span>Finance Management</span>
        </div>
      </div>

      <div className="sidebar-menu">
        <p className="menu-label">MAIN MENU</p>

        {menuItems.map((item) => {
          const Icon = item.icon;

          return (
            <div
              key={item.name}
              className={`menu-item ${item.name === page ? "active" : ""}`}
              onClick={() => onSelect(item.name)}
            >
              <Icon size={19} />
              <span>{item.name}</span>
            </div>
          );
        })}

        <p className="menu-label settings-label">PREFERENCES</p>

        <div className="menu-item">
          <Settings size={19} />
          <span>Settings</span>
        </div>
      </div>

      <div className="sidebar-footer">
        <LogOut size={19} />
        <span>Logout</span>
      </div>
    </aside>
  );
}

export default Sidebar;
