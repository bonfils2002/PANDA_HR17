import streamlit as st

st.set_page_config(
    page_title="PeopleCore HR",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0F172A;
    border-right: 1px solid #1E293B;
}
section[data-testid="stSidebar"] * { color: #CBD5E1 !important; }
section[data-testid="stSidebar"] .sidebar-title {
    color: #F8FAFC !important;
    font-size: 1.1rem;
    font-weight: 700;
    letter-spacing: 0.05em;
}

/* Main background */
.main { background: #F8FAFC; }

/* Metric cards */
.metric-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 1.25rem 1.5rem;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
}
.metric-card h3 { font-size: 0.75rem; font-weight: 600;
    color: #64748B; text-transform: uppercase; letter-spacing: 0.08em; margin: 0 0 0.5rem; }
.metric-card .value { font-size: 2rem; font-weight: 700; color: #0F172A; line-height: 1; }
.metric-card .delta { font-size: 0.8rem; margin-top: 0.35rem; }
.delta-up   { color: #10B981; }
.delta-down { color: #EF4444; }
.delta-neutral { color: #94A3B8; }

/* Section headers */
.section-header {
    font-size: 1rem; font-weight: 600; color: #0F172A;
    padding-bottom: 0.5rem;
    border-bottom: 2px solid #3B82F6;
    margin-bottom: 1rem;
    display: inline-block;
}

/* Table styling */
.stDataFrame { border-radius: 10px; overflow: hidden; }

/* Badges */
.badge {
    display: inline-block; padding: 2px 10px;
    border-radius: 9999px; font-size: 0.72rem; font-weight: 600;
}
.badge-green  { background: #D1FAE5; color: #065F46; }
.badge-red    { background: #FEE2E2; color: #991B1B; }
.badge-yellow { background: #FEF9C3; color: #854D0E; }
.badge-blue   { background: #DBEAFE; color: #1E40AF; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-title">👥 PeopleCore HR</div>', unsafe_allow_html=True)
    st.caption("Human Resources Platform")
    st.divider()

    page = st.radio(
        "Navigation",
        options=[
            "📊  Overview",
            "👤  Employees",
            "📅  Attendance",
            "🌴  Leave Management",
            "💰  Payroll",
            "🎯  Performance",
            "🔔  Recruitment",
            "⚙️  Settings",
        ],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Logged in as **HR Manager**")
    st.caption("🟢 System online")

# ── Page router ───────────────────────────────────────────────────────────────
page_key = page.split("  ")[1]

if page_key == "Overview":
    from pages import overview; overview.render()
elif page_key == "Employees":
    from pages import employees; employees.render()
elif page_key == "Attendance":
    from pages import attendance; attendance.render()
elif page_key == "Leave Management":
    from pages import leave; leave.render()
elif page_key == "Payroll":
    from pages import payroll; payroll.render()
elif page_key == "Performance":
    from pages import performance; performance.render()
elif page_key == "Recruitment":
    from pages import recruitment; recruitment.render()
elif page_key == "Settings":
    from pages import settings; settings.render()
