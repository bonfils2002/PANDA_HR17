"""pages/leave.py — Leave requests management and balance tracking."""
import streamlit as st
import pandas as pd
import plotly.express as px
from data.sample_data import leave_df, employees_df


def render():
    st.markdown("## 🌴 Leave Management")
    st.caption("Review, approve, and track all employee leave requests.")
    st.write("")

    # ── Summary KPIs ─────────────────────────────────────────────────────────
    total   = len(leave_df)
    pending = len(leave_df[leave_df["Status"] == "Pending"])
    approved= len(leave_df[leave_df["Status"] == "Approved"])
    rejected= len(leave_df[leave_df["Status"] == "Rejected"])
    avg_days= round(leave_df["Days"].mean(), 1)

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Requests", total)
    c2.metric("⏳ Pending",     pending)
    c3.metric("✅ Approved",    approved)
    c4.metric("❌ Rejected",    rejected)
    c5.metric("Avg Duration",  f"{avg_days} days")

    st.divider()

    # ── Filters & search ──────────────────────────────────────────────────────
    fc1, fc2, fc3 = st.columns(3)
    with fc1:
        status_f = st.selectbox("Filter by Status", ["All","Pending","Approved","Rejected"])
    with fc2:
        type_f = st.selectbox("Leave Type", ["All"] + sorted(leave_df["Leave Type"].unique().tolist()))
    with fc3:
        search = st.text_input("🔍 Search by name", placeholder="Employee name")

    df = leave_df.copy()
    if status_f != "All":
        df = df[df["Status"] == status_f]
    if type_f != "All":
        df = df[df["Leave Type"] == type_f]
    if search:
        df = df[df["Name"].str.contains(search, case=False)]

    # ── Pending approvals callout ─────────────────────────────────────────────
    if pending > 0:
        st.warning(f"⚠️  **{pending} leave request(s)** are awaiting your approval.")

    st.markdown('<div class="section-header">Leave Requests</div>', unsafe_allow_html=True)

    def _color_status(val):
        m = {"Approved":"color:#065F46;background:#D1FAE5",
             "Pending":"color:#92400E;background:#FEF3C7",
             "Rejected":"color:#991B1B;background:#FEE2E2"}
        return m.get(val, "")

    show = df[["Name","Leave Type","Start Date","End Date","Days","Status","Reason"]].reset_index(drop=True)
    styled = show.style.applymap(_color_status, subset=["Status"])
    st.dataframe(styled, use_container_width=True, hide_index=True, height=350)

    # ── Quick approve / reject for pending ────────────────────────────────────
    pending_df = leave_df[leave_df["Status"] == "Pending"]
    if not pending_df.empty:
        st.divider()
        st.markdown('<div class="section-header">Quick Actions — Pending Requests</div>', unsafe_allow_html=True)
        req_options = [f"{r['Name']} | {r['Leave Type']} | {r['Start Date']} → {r['End Date']}"
                       for _, r in pending_df.head(5).iterrows()]
        selected = st.selectbox("Select a request", req_options)
        btn_col1, btn_col2, _ = st.columns([1, 1, 3])
        if btn_col1.button("✅ Approve", type="primary"):
            st.success("Request approved! (Demo mode — connect your HRIS to persist changes.)")
        if btn_col2.button("❌ Reject"):
            st.error("Request rejected. (Demo mode)")

    st.divider()

    # ── Charts ────────────────────────────────────────────────────────────────
    ca, cb = st.columns(2)

    with ca:
        st.markdown('<div class="section-header">Leave Requests by Type</div>', unsafe_allow_html=True)
        by_type = leave_df["Leave Type"].value_counts().reset_index()
        by_type.columns = ["Leave Type","Count"]
        fig = px.bar(by_type, x="Leave Type", y="Count",
                     color="Count", color_continuous_scale=["#BFDBFE","#2563EB"],
                     text="Count")
        fig.update_layout(showlegend=False, coloraxis_showscale=False,
                          plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                          margin=dict(l=0,r=0,t=10,b=0), height=280,
                          font=dict(family="Inter",color="#374151"),
                          xaxis_title="", yaxis_title="Requests")
        fig.update_yaxes(showgrid=True, gridcolor="#F1F5F9")
        fig.update_xaxes(showgrid=False)
        st.plotly_chart(fig, use_container_width=True)

    with cb:
        st.markdown('<div class="section-header">Status Breakdown</div>', unsafe_allow_html=True)
        status_split = leave_df["Status"].value_counts().reset_index()
        status_split.columns = ["Status","Count"]
        fig2 = px.pie(status_split, names="Status", values="Count", hole=0.5,
                      color_discrete_map={"Approved":"#10B981","Pending":"#F59E0B","Rejected":"#EF4444"})
        fig2.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=280,
                           font=dict(family="Inter",color="#374151"))
        st.plotly_chart(fig2, use_container_width=True)
