# 💎 FinTrack: AI-Powered Personal Finance Dashboard
FinTrack is an advanced personal finance tracking application built using Python and Streamlit. It helps users monitor daily expenses, manage budgets, and visualize financial trends through an interactive dashboard.

# 🚀 Key Features
Real-time Financial Analytics: Instant metrics for Total Spending, Remaining Balance, and Budget Utilization.

Interactive Visualizations:

Sunburst Chart: Detailed breakdown of expenses by categories like Rent, Food, and Health.

Daily Spending Flow: Area charts to track spending trends over time.

Smart Forecasts: Uses average daily spend to predict end-of-month expenses and provides budget alerts.

Data Management: User-friendly form for quick entries, transaction history logs, and CSV report exports.

# 🛠️ Tech Stack
Language: Python 3.11 / 3.12

Framework: Streamlit

Libraries: Pandas (Data manipulation), Plotly (Interactive charts)

Storage: CSV-based data persistence

# 📁 Project Structure
```Plaintext
├── app.py              # Main application logic
├── data/
│   └── expenses.csv    # Live transaction database
├── src/
│   ├── ingest.py       # (Future) Data ingestion logic
│   └── analyze.py      # (Future) Advanced analytics & ML
├── db/                 # (Future) Database configuration
└── exports/            # Exported financial reports

# ⚙️ Quick Start

1. Install Requirements:
Bash
pip install streamlit pandas plotly

2. Run the App:
Bash
streamlit run app.py

# 📈 Future Scope
Machine Learning: Automated expense classification based on user habits.

Database Integration: Scaling to SQLite or MySQL for multi-user support.

Bank API: Direct integration to fetch real-time transaction data.
