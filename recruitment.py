"""pages/recruitment.py — Recruitment pipeline and candidate tracking."""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data.sample_data import recruitment_df


def render():
    st.markdown("## 🔔 Recruitment Pipeline")
    st.caption("Track open roles, candidates, and hiring funnel progress.")
    st.write("")

    # ── KPIs ──────────────────────────────────────────────────────────────────
    total     = len(recruitment_df)
    applied   = len(recruitment_df[recruitment_df["Stage"] == "Applied"])
    in_review = len(recruitment_df[recruitment_df["Stage"].isin(["Screening","Interview"])])
    offers    = len(recruitment_df[recruitment_df["Stage"] == "Offer"])
    hired     = len(recruitment_df[recruitment_df["Stage"] == "Hired"])

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Candidates", total)
    c2.metric("📥 Applied",       applied)
    c3.metric("🔍 In Review",     in_review)
    c4.metric("📄 Offers Out",    offers)
    c5.metric("✅ Hired",         hired)

    st.divider()

    # ── Funnel chart ──────────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Hiring Funnel</div>', unsafe_allow_html=True)
    funnel_order = ["Applied","Screening","Interview","Offer","Hired"]
    funnel_data  = (recruitment_df[recruitment_df["Stage"].isin(funnel_order)]
                    .groupby("Stage").size().reindex(funnel_order, fill_value=0).reset_index())
    funnel_data.columns = ["Stage","Count"]

    fig = go.Figure(go.Funnel(
        y=funnel_data["Stage"],
        x=funnel_data["Count"],
        textinfo="value+percent initial",
        marker=dict(color=["#DBEAFE","#93C5FD","#60A5FA","#3B82F6","#1D4ED8"]),
    ))
    fig.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                      margin=dict(l=0,r=0,t=10,b=0), height=300,
                      font=dict(family="Inter",color="#374151"))
    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ── Filters & table ───────────────────────────────────────────────────────
    col1, col2, col3 = st.columns(3)
    with col1:
        stage_f = st.selectbox("Stage", ["All"] + funnel_order + ["Rejected"])
    with col2:
        dept_f  = st.selectbox("Department", ["All"] + sorted(recruitment_df["Department"].unique()))
    with col3:
        source_f = st.selectbox("Source", ["All"] + sorted(recruitment_df["Source"].unique()))

    df = recruitment_df.copy()
    if stage_f  != "All": df = df[df["Stage"]      == stage_f]
    if dept_f   != "All": df = df[df["Department"] == dept_f]
    if source_f != "All": df = df[df["Source"]     == source_f]

    def _color_stage(val):
        m = {"Applied":"color:#1E40AF;background:#DBEAFE",
             "Screening":"color:#6B21A8;background:#F3E8FF",
             "Interview":"color:#92400E;background:#FEF3C7",
             "Offer":"color:#065F46;background:#D1FAE5",
             "Hired":"color:#064E3B;background:#A7F3D0",
             "Rejected":"color:#991B1B;background:#FEE2E2"}
        return m.get(val, "")

    st.markdown('<div class="section-header">Candidate Tracker</div>', unsafe_allow_html=True)
    show = df[["ID","Candidate","Role","Department","Stage","Applied On","Source"]].reset_index(drop=True)
    styled = show.style.applymap(_color_stage, subset=["Stage"])
    st.dataframe(styled, use_container_width=True, hide_index=True, height=350)

    st.divider()

    # ── Source & role charts ───────────────────────────────────────────────────
    ca, cb = st.columns(2)

    with ca:
        st.markdown('<div class="section-header">Candidates by Source</div>', unsafe_allow_html=True)
        src = recruitment_df["Source"].value_counts().reset_index()
        src.columns = ["Source","Count"]
        fig2 = px.pie(src, names="Source", values="Count", hole=0.5,
                      color_discrete_sequence=["#3B82F6","#10B981","#F59E0B","#8B5CF6"])
        fig2.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=280,
                           font=dict(family="Inter",color="#374151"))
        st.plotly_chart(fig2, use_container_width=True)

    with cb:
        st.markdown('<div class="section-header">Open Roles by Department</div>', unsafe_allow_html=True)
        role_dept = recruitment_df[~recruitment_df["Stage"].isin(["Hired","Rejected"])]
        dept_count = role_dept["Department"].value_counts().reset_index()
        dept_count.columns = ["Department","Candidates"]
        fig3 = px.bar(dept_count, x="Department", y="Candidates",
                      color="Candidates", color_continuous_scale=["#BFDBFE","#1D4ED8"],
                      text="Candidates")
        fig3.update_layout(showlegend=False, coloraxis_showscale=False,
                           plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=280,
                           font=dict(family="Inter",color="#374151"))
        fig3.update_yaxes(showgrid=True, gridcolor="#F1F5F9")
        fig3.update_xaxes(showgrid=False)
        st.plotly_chart(fig3, use_container_width=True)
