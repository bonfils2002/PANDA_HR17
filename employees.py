"""pages/employees.py — Full employee directory with filters and profile view."""
import streamlit as st
import pandas as pd
from data.sample_data import employees_df
import plotly.express as px


def render():
    st.markdown("## 👤 Employee Directory")
    st.caption("Search, filter, and manage your workforce.")
    st.write("")

    # ── Filters ───────────────────────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns([2, 1.5, 1.5, 1])
    with col1:
        search = st.text_input("🔍 Search by name or ID", placeholder="e.g. Alice or EMP001")
    with col2:
        dept_filter = st.selectbox("Department", ["All"] + sorted(employees_df["Department"].unique()))
    with col3:
        status_filter = st.selectbox("Status", ["All"] + sorted(employees_df["Status"].unique()))
    with col4:
        st.write("")
        st.write("")
        add_btn = st.button("➕ Add Employee", use_container_width=True, type="primary")

    if add_btn:
        st.info("📝 Employee onboarding form — connect your HRIS to enable this action.")

    # ── Filter logic ──────────────────────────────────────────────────────────
    df = employees_df.copy()
    if search:
        df = df[df["Name"].str.contains(search, case=False) |
                df["ID"].str.contains(search, case=False)]
    if dept_filter != "All":
        df = df[df["Department"] == dept_filter]
    if status_filter != "All":
        df = df[df["Status"] == status_filter]

    st.divider()

    # ── Summary metrics ───────────────────────────────────────────────────────
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Showing", f"{len(df)} employees")
    c2.metric("Active",  len(df[df["Status"] == "Active"]))
    c3.metric("On Leave", len(df[df["Status"] == "On Leave"]))
    c4.metric("Avg. Salary (RWF)", f"{df['Salary'].mean()/1000:.0f}K")

    st.write("")

    # ── Table ─────────────────────────────────────────────────────────────────
    display_cols = ["ID","Name","Department","Position","Status","Hire Date","Salary","Location"]

    def _color_status(val):
        colors = {"Active": "color:#065F46;background:#D1FAE5",
                  "On Leave": "color:#92400E;background:#FEF3C7",
                  "Probation": "color:#1E40AF;background:#DBEAFE"}
        return colors.get(val, "")

    styled = df[display_cols].style.applymap(_color_status, subset=["Status"])
    st.dataframe(styled, use_container_width=True, hide_index=True, height=400)

    st.divider()

    # ── Salary distribution chart ─────────────────────────────────────────────
    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown('<div class="section-header">Salary by Department</div>', unsafe_allow_html=True)
        sal = df.groupby("Department")["Salary"].mean().sort_values().reset_index()
        sal.columns = ["Department", "Avg Salary"]
        fig = px.bar(sal, x="Avg Salary", y="Department", orientation="h",
                     color="Avg Salary", color_continuous_scale=["#BFDBFE","#2563EB"],
                     text_auto=".2s")
        fig.update_layout(showlegend=False, coloraxis_showscale=False,
                          plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                          margin=dict(l=0,r=0,t=10,b=0), height=300,
                          font=dict(family="Inter",color="#374151"))
        fig.update_xaxes(showgrid=True, gridcolor="#F1F5F9")
        fig.update_yaxes(showgrid=False)
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.markdown('<div class="section-header">Headcount by Location</div>', unsafe_allow_html=True)
        loc = df["Location"].value_counts().reset_index()
        loc.columns = ["Location","Count"]
        fig2 = px.pie(loc, names="Location", values="Count", hole=0.5,
                      color_discrete_sequence=["#3B82F6","#10B981","#F59E0B","#8B5CF6"])
        fig2.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=300,
                           font=dict(family="Inter",color="#374151"))
        st.plotly_chart(fig2, use_container_width=True)

    # ── Employee detail view ──────────────────────────────────────────────────
    st.divider()
    st.markdown('<div class="section-header">Employee Profile Viewer</div>', unsafe_allow_html=True)
    selected_id = st.selectbox("Select an employee to view full profile", df["ID"].tolist())
    emp = df[df["ID"] == selected_id].iloc[0]

    with st.container():
        pc1, pc2, pc3 = st.columns([1, 1, 1])
        pc1.markdown(f"""
        **🆔 Employee ID:** {emp['ID']}  
        **👤 Name:** {emp['Name']}  
        **📧 Email:** {emp['Email']}  
        **📞 Phone:** {emp['Phone']}
        """)
        pc2.markdown(f"""
        **🏢 Department:** {emp['Department']}  
        **💼 Position:** {emp['Position']}  
        **📍 Location:** {emp['Location']}  
        **📅 Hire Date:** {emp['Hire Date']}
        """)
        pc3.markdown(f"""
        **✅ Status:** {emp['Status']}  
        **💰 Salary:** RWF {emp['Salary']:,}  
        """)
