import streamlit as st
import requests
import base64
from pathlib import Path

def load_logo_b64(path: str) -> str:
    return base64.b64encode(Path(path).read_bytes()).decode()

try:
    logo_b64 = load_logo_b64("images/Talan.png")
    logo_html = f'<img src="data:image/png;base64,{logo_b64}" style="height:120px; object-fit:contain;">'
except FileNotFoundError:
    # Fallback to text logo if image not found
    logo_html = '''<div class="logo-letters">
        <span class="l-blue">T</span><span class="l-green">A</span><span class="l-red">L</span><span class="l-yellow">A</span><span class="l-blue">N</span>
    </div>'''

st.set_page_config(page_title="Talan · Deploy", page_icon="🚀", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;900&family=Space+Mono&display=swap');

html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif !important;
    background-color: #F4F7FB !important;
    color: #1a2e44 !important;
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { max-width: 680px !important; padding-top: 2rem !important; }

.header-card {
    background: white;
    border-radius: 16px;
    padding: 28px 32px;
    margin-bottom: 24px;
    box-shadow: 0 2px 16px rgba(33,118,174,0.10);
    border-top: 5px solid #2176AE;
    display: flex;
    align-items: center;
    gap: 20px;
}
.logo-letters { font-size: 2.4rem; font-weight: 900; letter-spacing: 3px; line-height: 1; }
.l-blue   { color: #2176AE; }
.l-green  { color: #5BAD50; }
.l-red    { color: #C0254A; }
.l-yellow { color: #E8952A; }
.header-right { flex: 1; }
.header-tagline { font-size: 0.7rem; color: #8aa5be; letter-spacing: 2px; text-transform: uppercase; }
.header-title { font-size: 1.3rem; font-weight: 800; color: #1a2e44; margin-top: 2px; }
.header-sub { font-size: 0.78rem; color: #6b8caa; font-family: 'Space Mono', monospace; }
.status-pill {
    display: inline-flex; align-items: center; gap: 6px;
    background: #eaf7ec; border: 1px solid #b2dfb5;
    color: #2e7d32; border-radius: 20px;
    padding: 3px 12px; font-size: 0.7rem;
    font-family: 'Space Mono', monospace; margin-top: 8px;
}
.dot { width: 7px; height: 7px; background: #4CAF50; border-radius: 50%;
       display: inline-block; animation: blink 1.5s infinite; }
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.3} }

.section-tag {
    font-size: 0.65rem; font-weight: 700; letter-spacing: 2.5px;
    text-transform: uppercase; color: #2176AE;
    border-left: 3px solid #2176AE; padding-left: 8px;
    margin: 18px 0 8px;
}

.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: #F4F7FB !important;
    border: 1.5px solid #d0dff0 !important;
    border-radius: 8px !important;
    color: #1a2e44 !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.88rem !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #2176AE !important;
    box-shadow: 0 0 0 3px rgba(33,118,174,0.12) !important;
}
.stSelectbox > div > div {
    background: #F4F7FB !important;
    border: 1.5px solid #d0dff0 !important;
    border-radius: 8px !important;
}
.stTextInput label, .stTextArea label, .stSelectbox label {
    font-size: 0.8rem !important; font-weight: 700 !important;
    color: #3a5068 !important;
}

.stButton > button {
    width: 100% !important;
    background: linear-gradient(90deg, #2176AE, #1a5f8e) !important;
    color: white !important; border: none !important;
    border-radius: 10px !important; padding: 13px !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.95rem !important; font-weight: 800 !important;
    letter-spacing: 1px !important; text-transform: uppercase !important;
    box-shadow: 0 4px 14px rgba(33,118,174,0.30) !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    box-shadow: 0 6px 20px rgba(33,118,174,0.45) !important;
    transform: translateY(-1px) !important;
}

.stSuccess > div { background:#eaf7ec !important; border:1px solid #a5d6a7 !important; color:#2e7d32 !important; border-radius:10px !important; }
.stError   > div { background:#fdecea !important; border:1px solid #ef9a9a !important; color:#c62828 !important; border-radius:10px !important; }

.footer { text-align:center; font-size:0.68rem; color:#aabdd1;
          font-family:'Space Mono',monospace; margin-top:24px; letter-spacing:1px; }
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="header-card">
    {logo_html}
    <div class="header-right">
        <div class="header-tagline">Positive Innovation · Tunisia</div>
        <div class="header-title">Deployment Automation</div>
        <div class="header-sub">// configure · build · ship</div>
        <div class="status-pill"><span class="dot"></span> Pipeline Ready</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-tag">Source Control</div>', unsafe_allow_html=True)
col1, col2 = st.columns([3, 1])
with col1:
    repo_github = st.text_input("GitHub Repository URL", placeholder="https://github.com/org/repo")
with col2:
    branch = st.text_input("Branch", value="main")

st.markdown('<div class="section-tag">Cloud Target</div>', unsafe_allow_html=True)
col3, col4 = st.columns(2)
with col3:
    cloud_provider = st.selectbox("Cloud Provider", ["AWS", "Azure", "GCP"])
with col4:
    region = st.text_input("Region", placeholder="e.g. eu-west-1")

st.markdown('<div class="section-tag">CI/CD & Environment</div>', unsafe_allow_html=True)
cicd_platform = st.selectbox("CI/CD Platform", ["GitHub Actions", "GitLab CI"])
env_file = st.text_area(".env File Content", height=120, placeholder="KEY=value\nDB_HOST=...\nSECRET_KEY=...")

st.markdown("<br>", unsafe_allow_html=True)

if st.button("⚡ Launch Deployment Pipeline"):
    if not repo_github:
        st.error(" Please provide a GitHub repository URL.")
    else:
        try:
            response = requests.post("http://localhost:8000/projects/", json={
                "repo_github": repo_github, "branch": branch,
                "cloud_provider": cloud_provider, "env_file": env_file,
                "region": region, "cicd_platform": cicd_platform,
            })
            if response.status_code == 200:
                st.success("✅ Pipeline triggered! Check your CI/CD dashboard.")
            else:
                st.error(f"❌ Error {response.status_code}: {response.text}")
        except requests.exceptions.ConnectionError:
            st.error("❌ Backend unreachable. Start the API on port 8000.")

st.markdown('<div class="footer">TALAN TUNISIA &nbsp;·&nbsp; POSITIVE INNOVATION &nbsp;·&nbsp; v1.0</div>', unsafe_allow_html=True)