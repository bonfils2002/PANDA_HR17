"""pages/attendance.py — Daily attendance tracking and analytics."""
import streamlit as st
import pandas as pd
import plotly.express as px
from data.sample_data import attendance_df, employees_df
from datetime import date


def render():
    st.markdown("## 📅 Attendance Tracker")
    st.caption("Monitor daily check-ins, absences, and work-from-home patterns.")
    st.write("")

    # ── Date picker & filters ─────────────────────────────────────────────────
    col1, col2, col3 = st.columns(3)
    with col1:
        selected_date = st.date_input("Select Date", value=date.today())
    with col2:
        dept_list = ["All"] + sorted(employees_df["Department"].unique().tolist())
        dept_filter = st.selectbox("Department", dept_list)
    with col3:
        status_filter = st.selectbox("Attendance Status",
                                     ["All","Present","Absent","Late","Work From Home"])

    st.divider()

    # ── Today's KPIs ──────────────────────────────────────────────────────────
    day_df = attendance_df[attendance_df["Date"] == str(selected_date)]

    # Enrich with dept info
    day_df = day_df.merge(employees_df[["ID","Name","Department"]], left_on="Employee", right_on="ID", how="left")

    if dept_filter != "All":
        day_df = day_df[day_df["Department"] == dept_filter]
    if status_filter != "All":
        day_df = day_df[day_df["Status"] == status_filter]

    total_day = len(day_df)
    present   = len(day_df[day_df["Status"].isin(["Present","Work From Home"])])
    absent    = len(day_df[day_df["Status"] == "Absent"])
    late      = len(day_df[day_df["Status"] == "Late"])
    wfh       = len(day_df[day_df["Status"] == "Work From Home"])

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Records", total_day)
    c2.metric("✅ Present",   present)
    c3.metric("❌ Absent",    absent)
    c4.metric("⏰ Late",      late)
    c5.metric("🏠 WFH",       wfh)

    st.write("")

    # ── Attendance table ──────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Attendance Log</div>', unsafe_allow_html=True)

    show_cols = ["Employee","Name","Department","Status","Check In","Check Out"]
    cols_available = [c for c in show_cols if c in day_df.columns]

    def _color_att(val):
        m = {"Present":"color:#065F46;background:#D1FAE5",
             "Absent":"color:#991B1B;background:#FEE2E2",
             "Late":"color:#92400E;background:#FEF3C7",
             "Work From Home":"color:#1E40AF;background:#DBEAFE"}
        return m.get(val, "")

    if not day_df.empty:
        styled = day_df[cols_available].style.applymap(_color_att, subset=["Status"])
        st.dataframe(styled, use_container_width=True, hide_index=True)
    else:
        st.info("No records for the selected filters.")

    st.divider()

    # ── Charts ────────────────────────────────────────────────────────────────
    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown('<div class="section-header">30-Day Attendance Breakdown</div>', unsafe_allow_html=True)
        trend = attendance_df.groupby(["Date","Status"]).size().reset_index(name="Count")
        trend = trend[trend["Date"] >= str(date.today() - pd.Timedelta(days=30))]
        fig = px.bar(trend, x="Date", y="Count", color="Status", barmode="stack",
                     color_discrete_map={"Present":"#10B981","Absent":"#EF4444",
                                         "Late":"#F59E0B","Work From Home":"#3B82F6"})
        fig.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                          margin=dict(l=0,r=0,t=10,b=0), height=300,
                          font=dict(family="Inter",color="#374151"),
                          xaxis_title="", yaxis_title="Employees",
                          legend=dict(orientation="h", y=-0.25))
        fig.update_xaxes(tickangle=-45, showgrid=False)
        fig.update_yaxes(showgrid=True, gridcolor="#F1F5F9")
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.markdown('<div class="section-header">Today\'s Attendance Split</div>', unsafe_allow_html=True)
        today_df = attendance_df[attendance_df["Date"] == str(date.today())]
        split = today_df["Status"].value_counts().reset_index()
        split.columns = ["Status","Count"]
        fig2 = px.pie(split, names="Status", values="Count", hole=0.55,
                      color_discrete_sequence=["#10B981","#EF4444","#F59E0B","#3B82F6"])
        fig2.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=300,
                           font=dict(family="Inter",color="#374151"))
        st.plotly_chart(fig2, use_container_width=True)
