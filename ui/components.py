"""Reusable UI pieces and custom CSS for a modern look."""
CUSTOM_CSS = """
:root {
  --tosh-bg: #0f172a;
  --tosh-panel: #1e293b;
  --tosh-accent: #38bdf8;
  --tosh-accent-2: #a78bfa;
  --tosh-text: #e2e8f0;
  --tosh-muted: #94a3b8;
}

.gradio-container {
  max-width: 980px !important;
  margin: 0 auto !important;
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
}

.tosh-hero {
  text-align: center;
  padding: 28px 16px 8px;
  border-radius: 18px;
  background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
  border: 1px solid #334155;
  margin-bottom: 18px;
}

.tosh-hero h1 {
  font-size: 2.1rem;
  margin: 0 0 6px;
  background: linear-gradient(90deg, var(--tosh-accent), var(--tosh-accent-2));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  font-weight: 800;
}

.tosh-hero p {
  color: var(--tosh-muted);
  margin: 0;
  font-size: 0.95rem;
}

.tosh-card {
  background: var(--tosh-panel);
  border: 1px solid #334155;
  border-radius: 16px;
  padding: 18px !important;
}

.tosh-status {
  padding: 10px 14px;
  border-radius: 10px;
  background: #0f172a;
  border: 1px solid #334155;
  color: var(--tosh-text);
  font-size: 0.9rem;
}

.tosh-footer {
  text-align: center;
  color: var(--tosh-muted);
  font-size: 0.8rem;
  margin-top: 18px;
}
"""