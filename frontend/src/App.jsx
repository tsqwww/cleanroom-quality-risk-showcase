import { AlertTriangle, CheckCircle2, FileUp, RefreshCw } from "lucide-react";
import { useMemo, useState } from "react";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

function App() {
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const rows = result?.rows || [];
  const summary = result?.summary || {};
  const topIssues = useMemo(() => Object.entries(summary.issue_types || {}), [summary]);

  async function loadSynthetic() {
    setLoading(true);
    setError("");
    try {
      const response = await fetch(`${API_BASE_URL}/synthetic?rows=36`);
      if (!response.ok) throw new Error("Could not load synthetic demo rows.");
      setResult(await response.json());
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function uploadCsv(event) {
    const file = event.target.files?.[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);
    setLoading(true);
    setError("");

    try {
      const response = await fetch(`${API_BASE_URL}/analyze`, {
        method: "POST",
        body: formData,
      });
      if (!response.ok) {
        const payload = await response.json();
        throw new Error(Array.isArray(payload.detail) ? payload.detail.join(" ") : payload.detail);
      }
      setResult(await response.json());
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
      event.target.value = "";
    }
  }

  return (
    <main className="app-shell">
      <header className="topbar">
        <div>
          <p className="eyebrow">CSV quality demo</p>
          <h1>Clean Room Quality Risk Showcase</h1>
        </div>
        <div className="actions">
          <label className="button">
            <FileUp size={18} />
            <span>Upload CSV</span>
            <input type="file" accept=".csv,text/csv" onChange={uploadCsv} />
          </label>
          <button onClick={loadSynthetic} disabled={loading}>
            <RefreshCw size={18} />
            <span>{loading ? "Loading" : "Synthetic"}</span>
          </button>
        </div>
      </header>

      {error && (
        <section className="notice">
          <AlertTriangle size={18} />
          <span>{error}</span>
        </section>
      )}

      <section className="metrics">
        <Metric label="Rows" value={summary.row_count ?? 0} />
        <Metric label="Average risk" value={summary.average_risk_score ?? 0} />
        <Metric label="Pass" value={summary.quality_flags?.pass ?? 0} />
        <Metric label="Review" value={summary.quality_flags?.review ?? 0} />
        <Metric label="Fail" value={summary.quality_flags?.fail ?? 0} />
      </section>

      <section className="workspace">
        <aside className="panel">
          <h2>Issue Types</h2>
          <div className="issue-list">
            {topIssues.length === 0 && <p className="muted">No analyzed rows yet.</p>}
            {topIssues.map(([name, count]) => (
              <div className="issue" key={name}>
                <span>{name}</span>
                <strong>{count}</strong>
              </div>
            ))}
          </div>
        </aside>

        <section className="table-panel">
          <div className="table-heading">
            <h2>Rows</h2>
            <span>{rows.length} records</span>
          </div>
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Batch</th>
                  <th>Item</th>
                  <th>Segment</th>
                  <th>Planned</th>
                  <th>Observed</th>
                  <th>Deviation</th>
                  <th>Risk</th>
                  <th>Flag</th>
                  <th>Issue</th>
                </tr>
              </thead>
              <tbody>
                {rows.map((row, index) => (
                  <tr key={`${row.batch}-${row.item}-${index}`}>
                    <td>{row.batch}</td>
                    <td>{row.item}</td>
                    <td>{row.segment}</td>
                    <td>{row.planned_value}</td>
                    <td>{row.observed_value}</td>
                    <td>{row.deviation}</td>
                    <td>
                      <RiskBar value={row.risk_score} />
                    </td>
                    <td>
                      <Flag value={row.quality_flag} />
                    </td>
                    <td>{row.issue_type}</td>
                  </tr>
                ))}
                {rows.length === 0 && (
                  <tr>
                    <td colSpan="9" className="empty">
                      Upload a CSV or load synthetic rows.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </section>
      </section>
    </main>
  );
}

function Metric({ label, value }) {
  return (
    <div className="metric">
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  );
}

function RiskBar({ value }) {
  return (
    <div className="risk-cell">
      <div className="risk-track">
        <div className="risk-fill" style={{ width: `${Math.min(value, 100)}%` }} />
      </div>
      <span>{value}</span>
    </div>
  );
}

function Flag({ value }) {
  const pass = value === "pass";
  return (
    <span className={`flag ${value}`}>
      {pass && <CheckCircle2 size={14} />}
      {value}
    </span>
  );
}

export default App;

