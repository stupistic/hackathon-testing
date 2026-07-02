import { useState } from "react";
import axios from "axios";
import ResponseDisplay from "../components/ResponseDisplay";

const API = import.meta.env.VITE_API_URL || "http://localhost:8000";

export default function Dashboard() {
  const [state, setState] = useState({ loading: false, error: null, data: null });
  const [activeBtn, setActiveBtn] = useState(null);

  async function call(label, fn) {
    setActiveBtn(label);
    setState({ loading: true, error: null, data: null });
    try {
      const data = await fn();
      setState({ loading: false, error: null, data });
    } catch (e) {
      const msg = e.response?.data?.detail || e.message || "Request failed";
      setState({ loading: false, error: msg, data: null });
    } finally {
      setActiveBtn(null);
    }
  }

  const loadProducts = () =>
    call("products", async () => {
      const r = await axios.get(`${API}/products`);
      return r.data;
    });

  const makePayment = () =>
    call("payment", async () => {
      const r = await axios.post(`${API}/payment`, { product_id: 1, amount: 9.99 });
      return r.data;
    });

  const checkHealth = () =>
    call("health", async () => {
      const r = await axios.get(`${API}/health`);
      return r.data;
    });

  const buttons = [
    { label: "Load Products", id: "products", onClick: loadProducts },
    { label: "Make Payment", id: "payment", onClick: makePayment },
    { label: "Health", id: "health", onClick: checkHealth },
  ];

  return (
    <div style={s.page}>
      <h1 style={s.title}>Payment Service</h1>
      <p style={s.subtitle}>Demo Dashboard</p>
      <div style={s.btnRow}>
        {buttons.map(({ label, id, onClick }) => (
          <button
            key={id}
            style={{
              ...s.btn,
              ...(activeBtn === id ? s.btnActive : {}),
            }}
            onClick={onClick}
            disabled={state.loading}
          >
            {activeBtn === id ? "..." : label}
          </button>
        ))}
      </div>
      <ResponseDisplay {...state} />
    </div>
  );
}

const s = {
  page: {
    fontFamily: "'Courier New', Courier, monospace",
    maxWidth: "760px",
    margin: "64px auto",
    padding: "0 24px",
    color: "#c9d1d9",
  },
  title: {
    fontSize: "28px",
    fontWeight: 700,
    marginBottom: "4px",
    color: "#f0f6fc",
  },
  subtitle: {
    color: "#6e7681",
    marginBottom: "32px",
    fontSize: "14px",
  },
  btnRow: {
    display: "flex",
    gap: "12px",
    marginBottom: "28px",
    flexWrap: "wrap",
  },
  btn: {
    padding: "10px 22px",
    fontSize: "14px",
    cursor: "pointer",
    background: "#21262d",
    color: "#c9d1d9",
    border: "1px solid #30363d",
    borderRadius: "6px",
    transition: "background 0.15s",
    minWidth: "130px",
  },
  btnActive: {
    background: "#1f6feb",
    color: "#fff",
    borderColor: "#1f6feb",
  },
};
