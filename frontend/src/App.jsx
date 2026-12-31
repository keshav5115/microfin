import { useState } from "react";
import Sidebar from "./components/Sidebar";
import Customers from "./components/Customers";
import Dashboard from "./pages/Dashboard";
import "./App.css";

function App() {
  const [page, setPage] = useState("Dashboard");

  return (
    <div className="app-layout">
      <Sidebar page={page} onSelect={setPage} />
      {page === "Customers" ? (
        <main className="main-content" style={{ flex: 1, minWidth: 0, padding: 24 }}>
          <Customers />
        </main>
      ) : (
        <Dashboard />
      )}
    </div>
  );
}

export default App;