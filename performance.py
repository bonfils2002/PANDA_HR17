"""pages/performance.py — Quarterly performance reviews and ratings."""
import streamlit as st
import pandas as pd
import plotly.express as px
from data.sample_data import performance_df, employees_df


def render():
    st.markdown("## 🎯 Performance Management")
    st.caption("Track employee performance reviews, scores, and development trends.")
    st.write("")

    # ── Quarter filter ────────────────────────────────────────────────────────
    quarters = sorted(performance_df["Quarter"].unique())
    col1, col2 = st.columns([2,3])
    with col1:
        selected_q = st.selectbox("Select Quarter", quarters, index=len(quarters)-1)
    with col2:
        dept_f = st.selectbox("Department", ["All"] + sorted(performance_df["Department"].unique()))

    q_df = performance_df[performance_df["Quarter"] == selected_q]
    if dept_f != "All":
        q_df = q_df[q_df["Department"] == dept_f]

    st.divider()

    # ── KPIs ──────────────────────────────────────────────────────────────────
    avg   = round(q_df["Score"].mean(), 2)
    excellent = len(q_df[q_df["Rating"] == "Excellent"])
    needs_imp = len(q_df[q_df["Rating"] == "Needs Improvement"])
    top_dept  = q_df.groupby("Department")["Score"].mean().idxmax()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Avg Score",       f"{avg} / 5.0")
    c2.metric("⭐ Excellent",    excellent)
    c3.metric("⚠️ Needs Work",   needs_imp)
    c4.metric("🏆 Top Dept",     top_dept)

    st.write("")

    # ── Score distribution ────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Rating Distribution</div>', unsafe_allow_html=True)
    rating_order = ["Excellent","Good","Average","Needs Improvement"]
    rating_counts = q_df["Rating"].value_counts().reindex(rating_order, fill_value=0).reset_index()
    rating_counts.columns = ["Rating","Count"]

    fig = px.bar(rating_counts, x="Rating", y="Count",
                 color="Rating",
                 color_discrete_map={"Excellent":"#10B981","Good":"#3B82F6",
                                     "Average":"#F59E0B","Needs Improvement":"#EF4444"},
                 text="Count")
    fig.update_layout(showlegend=False, plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                      margin=dict(l=0,r=0,t=10,b=0), height=260,
                      font=dict(family="Inter",color="#374151"),
                      xaxis_title="", yaxis_title="Employees")
    fig.update_traces(textposition="outside")
    fig.update_yaxes(showgrid=True, gridcolor="#F1F5F9")
    fig.update_xaxes(showgrid=False)
    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ── Department performance ────────────────────────────────────────────────
    ca, cb = st.columns(2)

    with ca:
        st.markdown('<div class="section-header">Avg Score by Department</div>', unsafe_allow_html=True)
        dept_score = q_df.groupby("Department")["Score"].mean().sort_values().reset_index()
        fig2 = px.bar(dept_score, x="Score", y="Department", orientation="h",
                      color="Score", color_continuous_scale=["#FEF9C3","#10B981"],
                      text_auto=".1f")
        fig2.update_layout(showlegend=False, coloraxis_showscale=False,
                           plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=280,
                           font=dict(family="Inter",color="#374151"))
        fig2.update_xaxes(range=[0,5], showgrid=True, gridcolor="#F1F5F9")
        fig2.update_yaxes(showgrid=False)
        st.plotly_chart(fig2, use_container_width=True)

    with cb:
        st.markdown('<div class="section-header">Score Trend Over Quarters</div>', unsafe_allow_html=True)
        trend = performance_df.groupby("Quarter")["Score"].mean().reset_index()
        trend = trend.sort_values("Quarter")
        fig3 = px.line(trend, x="Quarter", y="Score", markers=True,
                       color_discrete_sequence=["#3B82F6"])
        fig3.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=280,
                           font=dict(family="Inter",color="#374151"),
                           yaxis=dict(range=[0,5]))
        fig3.update_yaxes(showgrid=True, gridcolor="#F1F5F9")
        fig3.update_xaxes(showgrid=False)
        st.plotly_chart(fig3, use_container_width=True)

    st.divider()

    # ── Employee review table ─────────────────────────────────────────────────
    st.markdown('<div class="section-header">Individual Scores</div>', unsafe_allow_html=True)

    def _color_rating(val):
        m = {"Excellent":"color:#065F46;background:#D1FAE5",
             "Good":"color:#1E40AF;background:#DBEAFE",
             "Average":"color:#92400E;background:#FEF3C7",
             "Needs Improvement":"color:#991B1B;background:#FEE2E2"}
        return m.get(val,"")

    show = q_df[["Employee","Name","Department","Score","Rating","Goals Met","Reviewer"]].reset_index(drop=True)
    styled = show.style.applymap(_color_rating, subset=["Rating"])
    st.dataframe(styled, use_container_width=True, hide_index=True, height=350)
