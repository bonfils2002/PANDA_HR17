# PeopleCore HR — HR Manager Dashboard

A professional, multi-page Human Resources dashboard built with **Streamlit** and **Plotly**. Designed for HR Managers who need a clean, data-driven view of their workforce in one place.

---

## 📋 Features

| Module | Description |
|---|---|
| 📊 Overview | Executive KPIs, headcount, attendance trend, payroll cost |
| 👤 Employees | Full directory, filters, salary analysis, profile viewer |
| 📅 Attendance | Daily log, check-in/out, 30-day trend |
| 🌴 Leave Management | Requests, approval workflow, leave type breakdown |
| 💰 Payroll | Monthly register, net vs gross, CSV export |
| 🎯 Performance | Quarterly reviews, rating distribution, trend charts |
| 🔔 Recruitment | Hiring funnel, candidate tracker, source analytics |
| ⚙️ Settings | Company config, account, integrations |

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/your-username/peoplecore-hr.git
cd peoplecore-hr
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the dashboard
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## ☁️ Deploy to Streamlit Cloud

1. Push the repo to GitHub (make sure `requirements.txt` is included)
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **New app** → select your repo → set **Main file path** to `app.py`
4. Click **Deploy** 🎉

---

## 📁 Project Structure

```
peoplecore-hr/
├── app.py                 # Entry point & sidebar navigation
├── requirements.txt       # Python dependencies
├── data/
│   ├── __init__.py
│   └── sample_data.py     # Centralized sample datasets
└── pages/
    ├── __init__.py
    ├── overview.py
    ├── employees.py
    ├── attendance.py
    ├── leave.py
    ├── payroll.py
    ├── performance.py
    ├── recruitment.py
    └── settings.py
```

---

## 🔧 Customizing for Production

- Replace `data/sample_data.py` with live API calls to your HRIS (SAP, BambooHR, etc.)
- Add authentication via `streamlit-authenticator`
- Connect payroll exports to a real payroll provider
- Enable database persistence with PostgreSQL / Supabase

---

## 🛠️ Tech Stack

- **[Streamlit](https://streamlit.io)** — UI framework
- **[Plotly](https://plotly.com/python/)** — Interactive charts
- **[Pandas](https://pandas.pydata.org)** — Data manipulation
- **[NumPy](https://numpy.org)** — Numerical computing

---

## 📄 License

MIT License — free to use, modify, and distribute.
