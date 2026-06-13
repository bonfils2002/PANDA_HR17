"""pages/settings.py — Application settings and HR configuration."""
import streamlit as st


def render():
    st.markdown("## ⚙️ Settings")
    st.caption("Configure your PeopleCore HR platform preferences.")
    st.write("")

    tab1, tab2, tab3 = st.tabs(["🏢  Company", "👤  Account", "🔗  Integrations"])

    # ── Company settings ──────────────────────────────────────────────────────
    with tab1:
        st.markdown("### Company Profile")
        c1, c2 = st.columns(2)
        with c1:
            st.text_input("Company Name", value="PeopleCore Corp")
            st.text_input("Industry", value="Technology")
            st.text_input("Headquarters", value="Kigali, Rwanda")
        with c2:
            st.text_input("Company Email", value="hr@peoplecore.rw")
            st.text_input("Phone", value="+250 788 000 000")
            st.selectbox("Timezone", ["Africa/Kigali","UTC","Europe/London","America/New_York"])

        st.markdown("### Payroll Configuration")
        p1, p2, p3 = st.columns(3)
        p1.number_input("Income Tax Rate (%)",  min_value=0, max_value=60, value=30)
        p2.number_input("Pension Rate (%)",     min_value=0, max_value=20, value=5)
        p3.selectbox("Pay Currency", ["RWF","USD","EUR","KES"])

        st.markdown("### Leave Policy")
        l1, l2, l3 = st.columns(3)
        l1.number_input("Annual Leave Days",   min_value=0, value=21)
        l2.number_input("Sick Leave Days",     min_value=0, value=10)
        l3.number_input("Maternity Leave Days",min_value=0, value=84)

        if st.button("💾 Save Company Settings", type="primary"):
            st.success("✅ Company settings saved!")

    # ── Account settings ──────────────────────────────────────────────────────
    with tab2:
        st.markdown("### My Profile")
        a1, a2 = st.columns(2)
        with a1:
            st.text_input("Full Name", value="HR Manager")
            st.text_input("Email", value="hrmanager@peoplecore.rw")
        with a2:
            st.text_input("Job Title", value="Human Resources Manager")
            st.selectbox("Role", ["HR Manager","HR Admin","Viewer"])

        st.markdown("### Security")
        st.text_input("Current Password", type="password")
        s1, s2 = st.columns(2)
        s1.text_input("New Password", type="password")
        s2.text_input("Confirm Password", type="password")

        st.markdown("### Notifications")
        st.toggle("Email alerts for pending leave requests", value=True)
        st.toggle("Weekly payroll reminders", value=True)
        st.toggle("New recruitment applications", value=True)
        st.toggle("Performance review due dates", value=False)

        if st.button("💾 Save Account Settings", type="primary"):
            st.success("✅ Account settings saved!")

    # ── Integrations ──────────────────────────────────────────────────────────
    with tab3:
        st.markdown("### Connected Systems")
        st.info("Connect your HRIS, payroll provider, or ATS to sync live data.")

        integrations = [
            ("🟢", "Google Workspace", "Connected", "Syncing email & calendar"),
            ("🔴", "SAP SuccessFactors", "Disconnected", "Employee data sync"),
            ("🔴", "QuickBooks Payroll", "Disconnected", "Payroll processing"),
            ("🔴", "LinkedIn Recruiter", "Disconnected", "Job postings & candidates"),
            ("🟡", "Slack", "Pending", "HR notifications"),
        ]

        for icon, name, status, desc in integrations:
            col1, col2, col3 = st.columns([3,1,1])
            with col1:
                st.markdown(f"**{name}**  \n{desc}")
            with col2:
                st.caption(f"{icon} {status}")
            with col3:
                btn_label = "Disconnect" if status == "Connected" else "Connect"
                st.button(btn_label, key=f"int_{name}")
            st.divider()

        st.markdown("### Data Export")
        ec1, ec2 = st.columns(2)
        ec1.button("📦 Export All Employee Data (CSV)", use_container_width=True)
        ec2.button("📦 Export Full Payroll History (CSV)", use_container_width=True)
