import streamlit as st

# -----------------------------#
#   Page & Theme (in-app CSS)
# -----------------------------#
st.set_page_config(
    page_title="Safe & Smart City Analytics",
    page_icon=":material/analytics:",
    layout="wide"
)

# Tsinghua-style palette (morados) + grises neutros
PALETTE = {
    "primary": "#7226a7",
    "primary_dark": "#4f1a74",
    "accent": "#b588e6",
    "bg": "#0e0e12",
    "panel": "#16161d",
    "text": "#e8e8f0",
    "muted": "#a8a8b8",
}

st.markdown(
    f"""
    <style>
      :root {{
        --primary: {PALETTE["primary"]};
        --primary-dark: {PALETTE["primary_dark"]};
        --accent: {PALETTE["accent"]};
        --bg: {PALETTE["bg"]};
        --panel: {PALETTE["panel"]};
        --text: {PALETTE["text"]};
        --muted: {PALETTE["muted"]};
      }}
      .stApp {{ background: var(--bg); color: var(--text); }}
      header[data-testid="stHeader"] {{ background: linear-gradient(90deg,var(--primary-dark),var(--primary)); }}
      .st-emotion-cache-16idsys p, .stMarkdown p {{ color: var(--text) !important; }}
      .stButton>button {{
        background: var(--primary);
        color: white; border: 0; border-radius: 10px;
      }}
      .stButton>button:hover {{ background: var(--primary-dark); }}
      .stSidebar, section[data-testid="stSidebar"] {{
        background: var(--panel) !important;
      }}
      div[data-testid="stSidebarNavItems"] a span {{ color: var(--text) !important; }}
      .stTabs [data-baseweb="tab-list"] {{ gap: .5rem; }}
      .stTabs [data-baseweb="tab"] {{ background: var(--panel); border-radius: 12px; }}
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------#
#   Roles & Session
# -----------------------------#
ROLES = ["Admin", "Decision Maker", "Citizen", "Guest"]

if "role" not in st.session_state:
    st.session_state.role = None

# -----------------------------#
#   Simple inline pages
#   (no rompen si no hay archivos)
# -----------------------------#
def login():
    st.header("Log in")
    st.write("Select your role to access the appropriate workspace.")
    role = st.selectbox("Choose your role", ROLES, index=ROLES.index("Guest"))
    col1, col2 = st.columns([1,1])
    with col1:
        if st.button("Log in", use_container_width=True):
            st.session_state.role = role
            st.rerun()
    with col2:
        if st.button("Continue as Guest", use_container_width=True):
            st.session_state.role = "Guest"
            st.rerun()

def logout():
    st.header("Log out")
    if st.button("Log out", use_container_width=True):
        st.session_state.role = None
        st.rerun()

def overview():
    st.header(":material/dashboard: Overview")
    st.caption("High-level KPIs and quick links.")
    k1,k2,k3,k4 = st.columns(4)
    k1.metric("Active Projects", "7", "+2")
    k2.metric("On-time Deliverables", "92%", "↑")
    k3.metric("Model Accuracy", "0.86 F1", "↑")
    k4.metric("Citizen Reports (24h)", "134", "↓")
    st.divider()
    st.subheader("What’s new")
    st.write("- New EDA slice for mobility vs incident rate\n- ML retraining scheduled weekly\n- Citizen feedback form refreshed")

def reports():
    st.header(":material/insights: Insights & Reports")
    tab1, tab2 = st.tabs([":material/assessment: Weekly", ":material/trending_up: Monthly"])
    with tab1:
        st.write("Attach your weekly narratives, charts and exports here.")
    with tab2:
        st.write("Month-over-month trends and executive summaries.")

def civic_feedback():
    st.header(":material/forum: Civic Channel")
    st.write("Citizens can submit issues, view status, and see resolved actions.")
    st.text_input("Describe an issue (location, time, details)")
    st.file_uploader("Attach image/video (optional)")
    st.selectbox("Category", ["Lighting", "Waste", "Safety", "Traffic", "Other"])
    if st.button("Submit"):
        st.success("Thanks! Your report was submitted.")

def help_center():
    st.header(":material/help: Help Center")
    st.write("Documentation, FAQs, and contact points.")

# -----------------------------#
#   External (your existing) pages
#   Keep paths you already had
# -----------------------------#
settings = st.Page("settings.py", title="Settings", icon=":material/settings:")

visualization = st.Page(
    "Visualization/visualization.py",
    title="Dashboard",
    icon=":material/monitoring:"
)

ml = st.Page(
    "ml/ml_analysis.py",
    title="Machine Learning",
    icon=":material/neurology:"
)

eda = st.Page(
    "EDA/eda.py",
    title="Exploratory Data Analysis",
    icon=":material/science:"
)

# New inline pages as Page objects
overview_page = st.Page(overview, title="Overview", icon=":material/dashboard:", default=False)
reports_page = st.Page(reports, title="Executive Reports", icon=":material/insights:")
civic_page = st.Page(civic_feedback, title="Citizen Reports", icon=":material/forum:")
help_page = st.Page(help_center, title="Help", icon=":material/help:")

logout_page = st.Page(logout, title="Log out", icon=":material/logout:")

# -----------------------------#
#   Role-based navigation
# -----------------------------#
role = st.session_state.role

# Branding
st.title("Safe & Smart City Analytics")
st.logo("images/horizontal_blue.png", icon_image="images/icon_blue.png")

# Menus by role
account_pages = [overview_page, settings, help_page, logout_page]
data_hub = [eda, visualization]
insights = [ml, reports_page]
civic = [civic_page]

page_dict = {}
if role in ["Admin"]:
    page_dict["Data Hub"] = data_hub
    page_dict["Insights"] = insights
    page_dict["Civic"] = civic
elif role in ["Decision Maker"]:
    page_dict["Insights"] = [overview_page, visualization, reports_page]
    page_dict["Data Hub"] = [eda]
elif role in ["Citizen"]:
    page_dict["Civic"] = civic
    page_dict["Insights"] = [overview_page]
elif role in ["Guest"]:
    page_dict["Insights"] = [overview_page, visualization]

# Default page flags
overview_page.default = True if role in ["Decision Maker", "Citizen", "Guest"] else False
visualization.default = True if role in ["Admin"] else False
ml.default = True if role in ["Admin"] else False
eda.default = True if role in ["Admin"] else False

# Build navigation (Account first always)
if role is not None:
    pg = st.navigation({"Account": account_pages} | page_dict)
else:
    # If no role yet, show only login
    pg = st.navigation([st.Page(login)])

pg.run()
