"""Modern blue/amber template UI styles for Tosh Translator — Polished High-Contrast Edition."""

CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
  --tosh-blue: #0077ff;
  --tosh-blue-deep: #0b3d91;
  --tosh-blue-soft: #dcebff;
  --tosh-blue-border: #7cb3ff;
  --tosh-amber: #ff9900;
  --tosh-amber-dark: #d97706;
  --tosh-bg: #eef4fc;
  --tosh-white: #ffffff;
  --tosh-text: #0f172a;
  --tosh-muted: #334155;
  --tosh-border: #cbd5e1;
}

body, .gradio-container, .gradio-container * {
  font-family: 'Inter', system-ui, -apple-system, sans-serif !important;
}

body, .gradio-container {
  background: var(--tosh-bg) !important;
  color: var(--tosh-text) !important;
}

.gradio-container {
  max-width: 1140px !important;
  margin: 0 auto !important;
  padding: 20px !important;
}

/* Top blue header bar */
.tosh-topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: linear-gradient(90deg, var(--tosh-blue-deep), var(--tosh-blue));
  color: #ffffff !important;
  padding: 18px 24px;
  border-radius: 18px;
  margin-bottom: 18px;
  box-shadow: 0 10px 28px rgba(0, 119, 255, 0.25);
}

.tosh-topbar h1 {
  margin: 0;
  font-size: 1.45rem;
  font-weight: 800;
  color: #ffffff !important;
}

.tosh-topbar p {
  margin: 4px 0 0;
  font-size: 0.88rem;
  color: #e0f2fe !important;
}

.tosh-topbar-badge {
  background: rgba(255, 255, 255, 0.2);
  border: 1px solid rgba(255, 255, 255, 0.45);
  color: #ffffff !important;
  padding: 6px 14px;
  border-radius: 999px;
  font-size: 0.8rem;
  font-weight: 700;
  white-space: nowrap;
}

/* Left welcome sidebar */
.tosh-welcome {
  background: linear-gradient(180deg, #0077ff 0%, #004ec2 100%);
  color: #ffffff !important;
  border-radius: 22px;
  padding: 28px 22px;
  text-align: center;
  box-shadow: 0 14px 32px rgba(0, 82, 204, 0.25);
}

.tosh-welcome h2 {
  font-size: 1.4rem;
  font-weight: 800;
  margin: 12px 0 8px;
  color: #ffffff !important;
}

.tosh-welcome p {
  font-size: 0.9rem;
  color: #e0f2fe !important;
  line-height: 1.5;
}

.tosh-welcome-icon {
  font-size: 3.2rem;
  margin: 10px 0;
}

/* White workspace card */
.tosh-card {
  background: #ffffff !important;
  border: 2px solid #bfdbfe !important;
  border-radius: 20px !important;
  padding: 22px !important;
  box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
}

/* Language header row */
.tosh-lang-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: #eff6ff;
  border: 1px solid #93c5fd;
  border-radius: 14px;
  padding: 12px 16px;
  margin-bottom: 14px;
  font-weight: 700;
  color: #0f172a !important;
}

.tosh-lang-pill {
  font-size: 0.95rem;
  color: #0f172a !important;
  font-weight: 700;
}

.tosh-swap-circle {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: #0077ff;
  color: #ffffff !important;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.1rem;
  font-weight: 700;
  box-shadow: 0 4px 10px rgba(0, 119, 255, 0.35);
}

/* Dropzone: crisp light blue background + dark text */
.tosh-dropzone,
.tosh-dropzone > div,
.tosh-dropzone label,
.tosh-dropzone span,
.tosh-dropzone p {
  color: #0f172a !important;
  font-weight: 600 !important;
}

.tosh-dropzone {
  border: 2px dashed #3b82f6 !important;
  border-radius: 16px !important;
  background: #e0edff !important;
  min-height: 160px;
}

.tosh-dropzone:hover {
  border-color: #0052cc !important;
  background: #cfe3ff !important;
}

/* Status panel */
.tosh-status,
.tosh-status * {
  color: #0f172a !important;
  font-size: 0.96rem !important;
  font-weight: 600 !important;
}

.tosh-status {
  background: #f0f7ff !important;
  border: 2px solid #93c5fd !important;
  border-radius: 14px !important;
  padding: 14px 16px !important;
  min-height: 64px;
}

/* File metadata banner */
.tosh-meta {
  background: #eff6ff !important;
  border: 1px solid #bfdbfe !important;
  border-radius: 10px !important;
  padding: 8px 12px !important;
  font-size: 0.86rem !important;
  color: #0f172a !important;
  font-weight: 600 !important;
}

.tosh-meta * {
  color: #0f172a !important;
}

/* Output preview textboxes & header bars */
.tosh-output-box,
.tosh-output-box > div,
.tosh-output-box label,
.tosh-output-box span,
.tosh-output-box .label-wrap,
.tosh-output-box .label-wrap span {
  color: #0b3d91 !important;
  background: #ffffff !important;
  font-weight: 800 !important;
}

.tosh-output-box textarea {
  background: #f8fbff !important;
  color: #0f172a !important;
  font-size: 0.98rem !important;
  line-height: 1.6 !important;
  border-radius: 12px !important;
  border: 1.5px solid #93c5fd !important;
  font-family: 'Inter', system-ui, sans-serif !important;
  padding: 12px !important;
}

/* Orange CTA button */
.tosh-cta {
  background: linear-gradient(180deg, #ff9900 0%, #d97706 100%) !important;
  border: none !important;
  border-radius: 14px !important;
  color: #ffffff !important;
  font-weight: 800 !important;
  font-size: 1.02rem !important;
  padding: 14px 22px !important;
  box-shadow: 0 8px 20px rgba(217, 119, 6, 0.35);
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.tosh-cta:hover {
  transform: translateY(-1px);
  box-shadow: 0 12px 26px rgba(217, 119, 6, 0.45);
}

/* Secondary reset button */
.tosh-reset {
  background: #e2e8f0 !important;
  color: #0f172a !important;
  border: 1px solid #cbd5e1 !important;
  border-radius: 14px !important;
  font-weight: 700 !important;
  padding: 14px 18px !important;
  transition: background 0.15s ease;
}

.tosh-reset:hover {
  background: #cbd5e1 !important;
}

/* Force light background + dark text on ALL Gradio form controls (fixes dark radio bar) */
.gradio-container label,
.gradio-container .gr-box,
.gradio-container .gr-input,
.gradio-container .gr-dropdown,
.gradio-container .gr-radio,
.gradio-container .gr-radio > div,
.gradio-container .gr-radio .wrap,
.gradio-container .gr-radio label,
.gradio-container .gr-radio .wrap label,
.gradio-container .gr-file,
.gradio-container select,
.gradio-container input {
  color: #0f172a !important;
  border-color: #93c5fd !important;
}

.gradio-container .gr-radio,
.gradio-container .gr-radio > div,
.gradio-container .gr-radio .wrap,
.gradio-container .gr-radio label,
.gradio-container .gr-radio .wrap label {
  background: #f8fbff !important;
}

.gradio-container .gr-radio label span {
  color: #0f172a !important;
  font-weight: 700 !important;
}

.gradio-container input[type="radio"] {
  accent-color: #0077ff !important;
}

.gradio-container .gr-dropdown,
.gradio-container .gr-file {
  background: #f8fbff !important;
  border: 1.5px solid #93c5fd !important;
  border-radius: 12px !important;
}

.gradio-container label span,
.gradio-container .label-wrap span {
  color: #0b3d91 !important;
  font-weight: 700 !important;
  font-size: 0.92rem !important;
}

.gradio-container .gr-file a,
.gradio-container .gr-file span {
  color: #0f172a !important;
  font-weight: 600 !important;
}

/* Bottom amber bar */
.tosh-bottom-bar {
  background: linear-gradient(90deg, #ff9900, #ffb733);
  color: #0f172a !important;
  border-radius: 14px;
  padding: 12px 18px;
  text-align: center;
  font-size: 0.88rem;
  font-weight: 800;
  margin-top: 18px;
}

/* Developer / Contact Footer */
.tosh-footer {
  text-align: center;
  margin-top: 18px;
  padding: 14px 12px;
  color: #334155 !important;
  font-size: 0.86rem;
  font-weight: 600;
  background: #ffffff;
  border: 1px solid #bfdbfe;
  border-radius: 14px;
  box-shadow: 0 4px 12px rgba(15, 23, 42, 0.05);
}

.tosh-footer a {
  color: #0052cc !important;
  font-weight: 800 !important;
  text-decoration: none;
  border-bottom: 1.5px solid #93c5fd;
  padding-bottom: 1px;
  transition: color 0.15s ease, border-color 0.15s ease;
}

.tosh-footer a:hover {
  color: #d97706 !important;
  border-color: #d97706;
}

/* Mobile responsiveness */
@media (max-width: 768px) {
  .tosh-topbar {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
    padding: 16px 18px;
  }
  .tosh-welcome {
    padding: 20px 16px;
  }
  .gradio-container {
    padding: 12px !important;
  }
  .tosh-card {
    padding: 16px !important;
  }
}

footer { display: none !important; }
"""


def topbar_html(app_name: str, tagline: str) -> str:
    return f"""
    <div class="tosh-topbar">
      <div>
        <h1>← {app_name}</h1>
        <p>{tagline}</p>
      </div>
      <div class="tosh-topbar-badge">PDF · DOCX · Swahili+</div>
    </div>
    """


def welcome_html() -> str:
    return """
    <div class="tosh-welcome">
      <div style="font-size:0.8rem;color:#dbeafe;text-transform:uppercase;letter-spacing:0.08em;font-weight:700;">
        Welcome to Our
      </div>
      <h2>PORTABLE<br/>TRANSLATOR</h2>
      <div class="tosh-welcome-icon">📚 ⇄</div>
      <p>
        Translating from and to many languages,<br/>
        right from the tip of your hand,<br/>
        anywhere you need it!
      </p>
      <p style="font-size:0.78rem;color:#dbeafe;margin-top:10px;opacity:0.88;">
        Free-tier tip: first load after inactivity may take ~1 minute to wake.
      </p>
    </div>
    """


def lang_header_html(source_label: str = "Document", target_label: str = "Swahili") -> str:
    return f"""
    <div class="tosh-lang-header">
      <span class="tosh-lang-pill">📄 {source_label}</span>
      <span class="tosh-swap-circle">⇄</span>
      <span class="tosh-lang-pill">🌍 {target_label}</span>
    </div>
    """


def bottom_bar_html() -> str:
    return (
        '<div class="tosh-bottom-bar">'
        '📄 Upload  ·  ⇄ Translate  ·  ⬇️ Download'
        '</div>'
    )


def developer_footer_html() -> str:
    return (
        '<div class="tosh-footer">'
        'Design and Developed by <b>Kepler Camp Codes</b> · '
        'Contact: <a href="mailto:info@adepteliteconsulting.com">'
        'info@adepteliteconsulting.com</a>'
        '</div>'
    )


def preview_placeholder_html() -> str:
    return """
    <div style="color:#334155;font-size:0.92rem;font-weight:600;padding:12px;
      background:#f0f7ff;border:1.5px dashed #93c5fd;border-radius:12px;">
      Your translated text will appear here once translation completes.
    </div>
    """
