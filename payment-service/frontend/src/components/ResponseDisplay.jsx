export default function ResponseDisplay({ loading, error, data }) {
  if (loading) return <p style={s.muted}>Loading...</p>;
  if (error) return <pre style={s.error}>{error}</pre>;
  if (data === null) return null;
  return <pre style={s.box}>{JSON.stringify(data, null, 2)}</pre>;
}

const s = {
  muted: { color: "#888", fontFamily: "monospace" },
  error: {
    background: "#1e0000",
    color: "#ff6b6b",
    padding: "16px",
    borderRadius: "6px",
    fontFamily: "monospace",
    whiteSpace: "pre-wrap",
    wordBreak: "break-word",
  },
  box: {
    background: "#0d1117",
    color: "#79c0ff",
    padding: "16px",
    borderRadius: "6px",
    fontFamily: "monospace",
    overflowX: "auto",
    lineHeight: 1.5,
  },
};
