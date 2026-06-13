"""
data/sample_data.py
Centralized sample data and shared helpers for PeopleCore HR.
"""
import pandas as pd
import numpy as np
from datetime import date, timedelta
import random

random.seed(42)
np.random.seed(42)

# ── Employees ─────────────────────────────────────────────────────────────────
DEPARTMENTS = ["Engineering", "Sales", "HR", "Finance", "Marketing", "Operations", "Legal"]
POSITIONS   = {
    "Engineering": ["Software Engineer", "DevOps Engineer", "QA Engineer", "Tech Lead"],
    "Sales":       ["Sales Rep", "Account Manager", "Sales Lead"],
    "HR":          ["HR Specialist", "Recruiter", "HR Manager"],
    "Finance":     ["Accountant", "Financial Analyst", "CFO"],
    "Marketing":   ["Marketing Specialist", "Content Writer", "Brand Manager"],
    "Operations":  ["Operations Analyst", "Project Manager", "COO"],
    "Legal":       ["Legal Counsel", "Compliance Officer"],
}
STATUSES = ["Active", "Active", "Active", "Active", "On Leave", "Probation"]

first_names = ["Alice","Bob","Carol","David","Eva","Frank","Grace","Henry",
               "Irene","James","Karen","Leo","Mia","Noah","Olivia","Paul",
               "Quinn","Rachel","Sam","Tina","Uma","Victor","Wendy","Xander",
               "Yara","Zoe","Aaron","Bella","Chris","Diana"]
last_names  = ["Uwase","Mugisha","Habimana","Nkurunziza","Ingabire","Bizimana",
               "Ndayisaba","Gasana","Kayitesi","Niyonzima","Smith","Johnson",
               "Williams","Brown","Jones","Garcia","Miller","Davis","Wilson","Moore"]

def _gen_employees(n=30):
    rows = []
    for i in range(1, n + 1):
        dept = random.choice(DEPARTMENTS)
        pos  = random.choice(POSITIONS[dept])
        start = date(2018,1,1) + timedelta(days=random.randint(0, 2000))
        salary = random.randint(45, 130) * 1000
        rows.append({
            "ID":         f"EMP{i:03d}",
            "Name":       f"{random.choice(first_names)} {random.choice(last_names)}",
            "Department": dept,
            "Position":   pos,
            "Status":     random.choice(STATUSES),
            "Hire Date":  start.strftime("%Y-%m-%d"),
            "Salary":     salary,
            "Email":      f"emp{i:03d}@company.com",
            "Phone":      f"+250 78{random.randint(1000000,9999999)}",
            "Location":   random.choice(["Kigali", "Musanze", "Huye", "Rubavu"]),
        })
    return pd.DataFrame(rows)

employees_df = _gen_employees(30)

# ── Attendance ─────────────────────────────────────────────────────────────────
def _gen_attendance():
    rows = []
    today = date.today()
    for emp in employees_df["ID"]:
        for offset in range(30):
            d = today - timedelta(days=offset)
            if d.weekday() >= 5:
                continue
            status = random.choices(
                ["Present","Absent","Late","Work From Home"],
                weights=[75,5,10,10])[0]
            check_in  = f"0{random.randint(7,9)}:{random.randint(0,59):02d} AM" if status != "Absent" else "—"
            check_out = f"0{random.randint(5,7)}:{random.randint(0,59):02d} PM" if status != "Absent" else "—"
            rows.append({"Employee":emp,"Date":str(d),"Status":status,
                         "Check In":check_in,"Check Out":check_out})
    return pd.DataFrame(rows)

attendance_df = _gen_attendance()

# ── Leave ─────────────────────────────────────────────────────────────────────
LEAVE_TYPES = ["Annual","Sick","Maternity","Paternity","Emergency","Unpaid"]

def _gen_leave():
    rows = []
    today = date.today()
    for i, emp in enumerate(employees_df["ID"]):
        n_req = random.randint(0, 3)
        for _ in range(n_req):
            start = today - timedelta(days=random.randint(-30, 60))
            end   = start + timedelta(days=random.randint(1, 10))
            status = random.choice(["Approved","Pending","Rejected"])
            rows.append({
                "Employee":    emp,
                "Name":        employees_df.loc[i,"Name"],
                "Leave Type":  random.choice(LEAVE_TYPES),
                "Start Date":  str(start),
                "End Date":    str(end),
                "Days":        (end - start).days,
                "Status":      status,
                "Reason":      random.choice(["Vacation","Medical check","Family event",
                                              "Personal","Maternity rest"]),
            })
    return pd.DataFrame(rows)

leave_df = _gen_leave()

# ── Payroll ────────────────────────────────────────────────────────────────────
def _gen_payroll():
    rows = []
    months = ["Jan","Feb","Mar","Apr","May","Jun"]
    for _, emp in employees_df.iterrows():
        for m in months:
            gross   = emp["Salary"] / 12
            tax     = gross * 0.30
            pension = gross * 0.05
            net     = gross - tax - pension
            rows.append({
                "Employee": emp["ID"],
                "Name":     emp["Name"],
                "Month":    m,
                "Gross":    round(gross),
                "Tax":      round(tax),
                "Pension":  round(pension),
                "Net Pay":  round(net),
                "Status":   random.choice(["Paid","Paid","Paid","Processing"]),
            })
    return pd.DataFrame(rows)

payroll_df = _gen_payroll()

# ── Performance ────────────────────────────────────────────────────────────────
def _gen_performance():
    rows = []
    quarters = ["Q1 2024","Q2 2024","Q3 2024","Q4 2024","Q1 2025"]
    for _, emp in employees_df.iterrows():
        for q in quarters:
            score = round(random.uniform(2.0, 5.0), 1)
            rows.append({
                "Employee":    emp["ID"],
                "Name":        emp["Name"],
                "Department":  emp["Department"],
                "Quarter":     q,
                "Score":       score,
                "Rating":      ("Excellent" if score>=4.5 else
                                "Good" if score>=3.5 else
                                "Average" if score>=2.5 else "Needs Improvement"),
                "Goals Met":   f"{random.randint(50,100)}%",
                "Reviewer":    "HR Manager",
            })
    return pd.DataFrame(rows)

performance_df = _gen_performance()

# ── Recruitment ────────────────────────────────────────────────────────────────
def _gen_recruitment():
    roles   = ["Senior Engineer","Data Analyst","Sales Lead","HR Coordinator",
                "Finance Manager","DevOps Engineer","Marketing Specialist"]
    stages  = ["Applied","Screening","Interview","Offer","Hired","Rejected"]
    rows = []
    for i in range(40):
        role  = random.choice(roles)
        stage = random.choices(stages, weights=[30,25,20,10,8,7])[0]
        rows.append({
            "ID":         f"REQ{i+1:03d}",
            "Candidate":  f"{random.choice(first_names)} {random.choice(last_names)}",
            "Role":       role,
            "Department": random.choice(DEPARTMENTS),
            "Stage":      stage,
            "Applied On": str(date.today()-timedelta(days=random.randint(1,90))),
            "Source":     random.choice(["LinkedIn","Referral","Job Board","Website"]),
        })
    return pd.DataFrame(rows)

recruitment_df = _gen_recruitment()
