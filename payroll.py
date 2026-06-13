"""pages/payroll.py — Monthly payroll summary and individual breakdowns."""
import streamlit as st
import pandas as pd
import plotly.express as px
from data.sample_data import payroll_df, employees_df


def render():
    st.markdown("## 💰 Payroll Management")
    st.caption("Track monthly salaries, deductions, and net pay across the organization.")
    st.write("")

    # ── Month selector ────────────────────────────────────────────────────────
    months = sorted(payroll_df["Month"].unique().tolist(),
                    key=lambda m: ["Jan","Feb","Mar","Apr","May","Jun","Jul",
                                   "Aug","Sep","Oct","Nov","Dec"].index(m))
    selected_month = st.selectbox("Select Payroll Month", months, index=len(months)-1)

    month_df = payroll_df[payroll_df["Month"] == selected_month]

    st.divider()

    # ── KPIs ──────────────────────────────────────────────────────────────────
    total_gross = month_df["Gross"].sum()
    total_net   = month_df["Net Pay"].sum()
    total_tax   = month_df["Tax"].sum()
    total_pen   = month_df["Pension"].sum()
    paid_count  = len(month_df[month_df["Status"] == "Paid"])
    total_count = len(month_df)

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Gross (RWF)", f"{total_gross/1_000_000:.1f}M")
    c2.metric("Total Net Pay (RWF)", f"{total_net/1_000_000:.1f}M")
    c3.metric("Total Tax",   f"{total_tax/1_000_000:.1f}M")
    c4.metric("Total Pension", f"{total_pen/1_000_000:.1f}M")
    c5.metric("Paid / Total", f"{paid_count}/{total_count}")

    st.write("")

    # ── Filters ───────────────────────────────────────────────────────────────
    col1, col2 = st.columns([2,1])
    with col1:
        search = st.text_input("🔍 Search employee", placeholder="Name or ID")
    with col2:
        pay_status = st.selectbox("Payment Status", ["All","Paid","Processing"])

    df = month_df.copy()
    if search:
        df = df[df["Name"].str.contains(search, case=False) |
                df["Employee"].str.contains(search, case=False)]
    if pay_status != "All":
        df = df[df["Status"] == pay_status]

    # ── Table ─────────────────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Payroll Register</div>', unsafe_allow_html=True)

    def _color_pay(val):
        return ("color:#065F46;background:#D1FAE5" if val == "Paid"
                else "color:#92400E;background:#FEF3C7")

    show = df[["Employee","Name","Gross","Tax","Pension","Net Pay","Status"]].reset_index(drop=True)
    show["Gross"]   = show["Gross"].map("RWF {:,.0f}".format)
    show["Tax"]     = show["Tax"].map("RWF {:,.0f}".format)
    show["Pension"] = show["Pension"].map("RWF {:,.0f}".format)
    show["Net Pay"] = show["Net Pay"].map("RWF {:,.0f}".format)

    styled = show.style.applymap(_color_pay, subset=["Status"])
    st.dataframe(styled, use_container_width=True, hide_index=True, height=380)

    # ── Export button ─────────────────────────────────────────────────────────
    csv = month_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label=f"⬇️ Export {selected_month} Payroll as CSV",
        data=csv,
        file_name=f"payroll_{selected_month}.csv",
        mime="text/csv",
    )

    st.divider()

    # ── Charts ────────────────────────────────────────────────────────────────
    ca, cb = st.columns(2)

    with ca:
        st.markdown('<div class="section-header">Net Pay vs Gross by Month</div>', unsafe_allow_html=True)
        monthly = payroll_df.groupby("Month")[["Gross","Net Pay"]].sum().reset_index()
        monthly = monthly.sort_values("Month", key=lambda col: col.map(
            {"Jan":1,"Feb":2,"Mar":3,"Apr":4,"May":5,"Jun":6}))
        fig = px.line(monthly, x="Month", y=["Gross","Net Pay"],
                      color_discrete_sequence=["#3B82F6","#10B981"],
                      markers=True)
        fig.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                          margin=dict(l=0,r=0,t=10,b=0), height=280,
                          font=dict(family="Inter",color="#374151"),
                          xaxis_title="", yaxis_title="RWF",
                          legend=dict(orientation="h", y=-0.3))
        fig.update_yaxes(showgrid=True, gridcolor="#F1F5F9")
        fig.update_xaxes(showgrid=False)
        st.plotly_chart(fig, use_container_width=True)

    with cb:
        st.markdown('<div class="section-header">Payroll Cost Distribution</div>', unsafe_allow_html=True)
        dist = pd.DataFrame({
            "Category": ["Net Pay","Tax","Pension"],
            "Amount": [total_net, total_tax, total_pen]
        })
        fig2 = px.pie(dist, names="Category", values="Amount", hole=0.55,
                      color_discrete_sequence=["#10B981","#EF4444","#F59E0B"])
        fig2.update_layout(plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                           margin=dict(l=0,r=0,t=10,b=0), height=280,
                           font=dict(family="Inter",color="#374151"))
        st.plotly_chart(fig2, use_container_width=True)
