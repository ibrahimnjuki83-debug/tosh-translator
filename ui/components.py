"""Modern blue/amber template UI styles for Tosh Translator."""

CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
  --tosh-blue: #0077ff;
  --tosh-blue-deep: #0b3d91;
  --tosh-blue-soft: #eaf3ff;
  --tosh-amber: #ff8800;
  --tosh-amber-dark: #e7b000;
  --tosh-bg: #f4f7fb;
  --tosh-white: #6abf15;
  --tosh-text: #033a94;
  --tosh-muted: #64748b;
  --tosh-border: #dbe4f0;
}

body, .gradio-container {
  font-family: 'Inter', system-ui, -apple-system, sans-serif !important;
  background: var(--tosh-bg) !important;
  color: var(--tosh-text) !important;
}

.gradio-container {
  max-width: 1120px !important;
  margin: 0 auto !important;
  padding: 20px !important;
}

/* Top blue header bar (matches phone header) */
.tosh-topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: linear-gradient(90deg, var(--tosh-blue-deep), var(--tosh-blue));
  color: white;
  padding: 18px 24px;
  border-radius: 18px;
  margin-bottom: 18px;
  box-shadow: 0 10px 28px rgba(0, 119, 255, 0.25);
}

.tosh-topbar h1 {
  margin: 0;
  font-size: 1.45rem;
  font-weight: 700;
  letter-spacing: -0.02em;
}

.tosh-topbar p {
  margin: 4px 0 0;
  font-size: 0.86rem;
  opacity: 0.88;
}

.tosh-topbar-badge {
  background: rgba(255, 255, 255, 0.16);
  border: 1px solid rgba(255, 255, 255, 0.25);
  color: #fff;
  padding: 6px 12px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 600;
}

/* Left welcome sidebar (matches blue onboarding screen) */
.tosh-welcome {
  background: linear-gradient(180deg, #0077ff 0%, #0052cc 100%);
  color: white;
  border-radius: 22px;
  padding: 28px 22px;
  text-align: center;
  box-shadow: 0 14px 32px rgba(0, 82, 204, 0.25);
}

.tosh-welcome h2 {
  font-size: 1.4rem;
  font-weight: 800;
  margin: 12px 0 8px;
  letter-spacing: 0.02em;
}

.tosh-welcome p {
  font-size: 0.88rem;
  opacity: 0.9;
  line-height: 1.5;
}

.tosh-welcome-icon {
  font-size: 3.2rem;
  margin: 10px 0;
}

/* White content cards */
.tosh-card {
  background: var(--tosh-white) !important;
  border: 1px solid var(--tosh-border) !important;
  border-radius: 20px !important;
  padding: 20px !important;
  box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
}

/* Language header row with circular swap icon */
.tosh-lang-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: #f8fbff;
  border: 1px solid var(--tosh-border);
  border-radius: 14px;
  padding: 12px 16px;
  margin-bottom: 14px;
  font-weight: 600;
}

.tosh-lang-pill {
  font-size: 0.92rem;
  color: var(--tosh-text);
}

.tosh-swap-circle {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: var(--tosh-blue);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1rem;
  box-shadow: 0 4px 10px rgba(0, 119, 255, 0.35);
}

/* Dropzone: light blue-gray panel matching source box */
.tosh-dropzone {
  border: 1.5px dashed #9cc2ff !important;
  border-radius: 16px !important;
  background: var(--tosh-blue-soft) !important;
  min-height: 150px;
}

.tosh-dropzone:hover {
  border-color: var(--tosh-blue) !important;
  background: #dfeeff !important;
}

/* Result panel: blue card like the right phone screen */
.tosh-result-panel {
  background: linear-gradient(180deg, var(--tosh-blue) 0%, var(--tosh-blue-deep) 100%) !important;
  color: white !important;
  border-radius: 16px !important;
  padding: 16px !important;
  min-height: 150px;
}

.tosh-status {
  background: var(--tosh-blue-soft) !important;
  border: 1px solid #cfe2ff !important;
  border-radius: 14px !important;
  padding: 14px 16px !important;
  color: var(--tosh-text) !important;
  font-size: 0.92rem !important;
  min-height: 64px;
}

/* Orange bottom action button (matches bottom bar) */
.tosh-cta {
  background: linear-gradient(180deg, var(--tosh-amber) 0%, var(--tosh-amber-dark) 100%) !important;
  border: none !important;
  border-radius: 14px !important;
  color: white !important;
  font-weight: 700 !important;
  font-size: 1rem !important;
  padding: 14px 20px !important;
  box-shadow: 0 8px 20px rgba(255, 153, 0, 0.32);
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.tosh-cta:hover {
  transform: translateY(-1px);
  box-shadow: 0 12px 26px rgba(255, 153, 0, 0.42);
}

/* Bottom amber bar */
.tosh-bottom-bar {
  background: linear-gradient(90deg, var(--tosh-amber), #ffb733);
  color: white;
  border-radius: 14px;
  padding: 12px 18px;
  text-align: center;
  font-size: 0.85rem;
  font-weight: 600;
  margin-top: 18px;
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
      <div style="font-size:0.78rem;opacity:0.85;text-transform:uppercase;letter-spacing:0.08em;">
        Welcome to Our
      </div>
      <h2>PORTABLE<br/>TRANSLATOR</h2>
      <div class="tosh-welcome-icon">📚 ⇄</div>
      <p>
        Translating from and to many languages,<br/>
        right from the tip of your hand,<br/>
        anywhere you need it!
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