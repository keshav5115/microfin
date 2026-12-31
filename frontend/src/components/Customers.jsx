import { useEffect, useState } from "react";
import "./Customers.css";

const API = `${import.meta.env.VITE_API_URL ?? "http://localhost:8000"}/api/v1/customers`;
const EMPTY = { full_name: "", phone: "", address: "" };

export default function Customers() {
  const [form, setForm] = useState(EMPTY);
  const [customers, setCustomers] = useState([]);
  const [message, setMessage] = useState("");
  const [version, setVersion] = useState(0);

  useEffect(() => {
    fetch(`${API}?limit=50`)
      .then((res) => {
        if (!res.ok) throw new Error();
        return res.json();
      })
      .then(setCustomers)
      .catch(() => setMessage("Couldn't load customers. Check the backend."));
  }, [version]);

  const update = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  async function register(e) {
    e.preventDefault();
    setMessage("");
    try {
      const res = await fetch(API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(form),
      });
      const body = await res.json();
      if (!res.ok) {
        setMessage(typeof body.detail === "string" ? body.detail : "Check the name and phone number.");
        return;
      }
      setMessage(`${body.full_name} registered.`);
      setForm(EMPTY);
      setVersion((v) => v + 1);
    } catch {
      setMessage("Couldn't reach the server.");
    }
  }

  return (
    <div className="customers">
      <h2>Register customer</h2>
      <form onSubmit={register}>
        <input name="full_name" placeholder="Full name" value={form.full_name} onChange={update} required minLength={2} />
        <input name="phone" placeholder="10-digit phone" value={form.phone} onChange={update} required pattern="\d{10}" maxLength={10} />
        <input name="address" placeholder="Address" value={form.address} onChange={update} maxLength={300} />
        <button>Register customer</button>
      </form>
      {message && <p role="status">{message}</p>}

      <h2>Customers</h2>
      <table>
        <thead>
          <tr><th>Name</th><th>Phone</th><th>Address</th><th>Status</th></tr>
        </thead>
        <tbody>
          {customers.map((c) => (
            <tr key={c.id}>
              <td>{c.full_name}</td>
              <td>{c.phone}</td>
              <td>{c.address}</td>
              <td>{c.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}