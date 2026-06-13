"""pages/overview.py — Executive summary dashboard."""
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from data.sample_data import employees_df, attendance_df, leave_df, payroll_df, performance_df


def _metric(col, label, value, delta=None, delta_dir="neutral"):
    dir_class = f"delta-{delta_dir}"
    arrow = "▲" if delta_dir == "up" else ("▼" if delta_dir == "down" else "")
    delta_html = f'<div class="delta {dir_class}">{arrow} {delta}</div>' if delta else ""
    col.markdown(f"""
    <div class="metric-card">
        <h3>{label}</h3>
        <div class="value">{value}</div>
        {delta_html}
    </div>""", unsafe_allow_html=True)


def render():
    st.markdown("## 📊 HR Overview")
    st.caption("Live snapshot of workforce health and activity.")
    st.write("")

    # ── KPI row ───────────────────────────────────────────────────────────────
    total   = len(employees_df)
    active  = len(employees_df[employees_df["Status"] == "Active"])
    on_leave= len(employees_df[employees_df["Status"] == "On Leave"])
    today_att = attendance_df[attendance_df["Date"] == str(pd.Timestamp.today().date())]
    present = len(today_att[today_att["Status"] == "Present"])
    open_jobs = 12  # static demo value

    c1, c2, c3, c4, c5 = st.columns(5)
    _metric(c1, "Total Employees",  total,    "+2 this month",   "up")
    _metric(c2, "Active Staff",      active,   f"{round(active/total*100)}% of total", "neutral")
    _metric(c3, "On Leave Today",    on_leave, "2 pending approval", "neutral")
    _metric(c4, "Present Today",     present,  f"{round(present/active*100) if active else 0}% rate", "up")
    _metric(c5, "Open Positions",    open_jobs,"3 offers pending", "down")

    st.write("")
    st.divider()

    # ── Charts row 1 ──────────────────────────────────────────────────────────
    col_a, col_b = st.columns([1.2, 1])

    with col_a:
        st.markdown('<div class="section-header">Headcount by Department</div>', unsafe_allow_html=True)
        dept_counts = employees_df["Department"].value_counts().reset_index()
        dept_counts.columns = ["Department", "Count"]
        fig = px.bar(dept_counts, x="Department", y="Count",
                     color="Count",
                     color_continuous_scale=["#DBEAFE","#3B82F6","#1E40AF"],
                     text="Count")
        fig.update_layout(showlegend=False, coloraxis_showscale=False,
                          plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                          margin=dict(l=0,r=0,t=10,b=0), height=280,
                          font=dict(family="Inter",color="#374151"))
        fig.update_traces(textposition="outside")
        fig.update_yaxes(showgrid=True, gridcolor="#F1F5F9", zeroline=False)
        fig.update_xaxes(showgrid=False)
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.markdown('<div class="section-header">Employment Status</div>', unsafe_allow_html=True)
        status_counts = employees_df["Status"].value_counts().reset_index()
        status_counts.columns = ["Status","Count"]
        fig2 = px.pie(status_counts, names="Status", values="Count",
                      color_discrete_sequence=["#3B82F6","#10B981","#F59E0B","#EF4444"],
                      hole=0.55)
        fig2.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=280,
                           font=dict(family="Inter",color="#374151"),
                           legend=dict(orientation="v", x=1, y=0.5))
        fig2.update_traces(textinfo="percent+label")
        st.plotly_chart(fig2, use_container_width=True)

    st.divider()

    # ── Charts row 2 ──────────────────────────────────────────────────────────
    col_c, col_d = st.columns(2)

    with col_c:
        st.markdown('<div class="section-header">Attendance Trend (Last 30 Days)</div>', unsafe_allow_html=True)
        trend = (attendance_df[attendance_df["Status"].isin(["Present","Work From Home"])]
                 .groupby("Date").size().reset_index(name="Present"))
        trend = trend.tail(20)
        fig3 = px.area(trend, x="Date", y="Present",
                       color_discrete_sequence=["#3B82F6"])
        fig3.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=260,
                           font=dict(family="Inter",color="#374151"),
                           xaxis_title="", yaxis_title="Headcount")
        fig3.update_yaxes(showgrid=True, gridcolor="#F1F5F9", zeroline=False)
        fig3.update_xaxes(showgrid=False, tickangle=-45)
        st.plotly_chart(fig3, use_container_width=True)

    with col_d:
        st.markdown('<div class="section-header">Monthly Payroll Cost (RWF)</div>', unsafe_allow_html=True)
        month_payroll = payroll_df.groupby("Month")["Net Pay"].sum().reset_index()
        fig4 = px.bar(month_payroll, x="Month", y="Net Pay",
                      color_discrete_sequence=["#10B981"], text_auto=".2s")
        fig4.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=260,
                           font=dict(family="Inter",color="#374151"),
                           xaxis_title="", yaxis_title="Net Pay (RWF)")
        fig4.update_yaxes(showgrid=True, gridcolor="#F1F5F9", zeroline=False)
        fig4.update_xaxes(showgrid=False)
        st.plotly_chart(fig4, use_container_width=True)

    st.divider()

    # ── Recent activity table ─────────────────────────────────────────────────
    st.markdown('<div class="section-header">Recent Leave Requests</div>', unsafe_allow_html=True)
    recent_leave = leave_df.sort_values("Start Date", ascending=False).head(6)
    st.dataframe(
        recent_leave[["Name","Leave Type","Start Date","End Date","Days","Status"]],
        use_container_width=True,
        hide_index=True,
    )
