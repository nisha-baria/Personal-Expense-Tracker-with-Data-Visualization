import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

# --- CONFIGURATION & STYLING ---
st.set_page_config(page_title="FinTrack Elite", layout="wide")

st.markdown("""
    <style>
    div[data-testid="stMetric"] { background-color: #1e2130; border-radius: 15px; padding: 20px; border: 1px solid #3d4466; }
    .main { background-color: #0e1117; }
    h1, h2, h3 { color: #00CC96 !important; }
    </style>
    """, unsafe_allow_html=True)

if not os.path.exists('data'): os.makedirs('data')

# --- DATA ENGINE ---
def load_data():
    file_path = 'data/expenses.csv'
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        df['Date'] = pd.to_datetime(df['Date'])
        df['Month'] = df['Date'].dt.strftime('%B %Y')
        return df
    return pd.DataFrame(columns=['Date', 'Category', 'Amount', 'Notes', 'Month'])

def save_data(df):
    df.to_csv('data/expenses.csv', index=False)

df = load_data()

# --- SIDEBAR: OPERATIONS ---
with st.sidebar:
    st.title("⚙️ Operations")
    budget_goal = st.number_input("Monthly Budget Limit (₹)", min_value=1000, value=50000, step=500)
    
    with st.expander("📝 Quick Entry", expanded=True):
        with st.form("main_form", clear_on_submit=True):
            d = st.date_input("Date", datetime.now())
            c = st.selectbox("Category", ["Salary", "Food", "Transport", "Shopping", "Bills", "Rent", "Investment", "Health"])
            a = st.number_input("Amount (₹)", min_value=0.0)
            n = st.text_input("Notes")
            if st.form_submit_button("Add Record") and a > 0:
                new_data = {'Date': pd.to_datetime(d), 'Category': c, 'Amount': a, 'Notes': n, 'Month': d.strftime('%B %Y')}
                df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
                save_data(df)
                st.rerun()

    st.divider()
    if st.button("🗑️ Reset All Data"):
        save_data(pd.DataFrame(columns=['Date', 'Category', 'Amount', 'Notes', 'Month']))
        st.rerun()

# --- MAIN DASHBOARD LOGIC ---
st.title("💎 FinTrack Command Center")

if not df.empty:
    # Separate Income (Salary) and Expenses
    total_income = df[df['Category'] == 'Salary']['Amount'].sum()
    total_expense = df[df['Category'] != 'Salary']['Amount'].sum()
    balance = total_income - total_expense
    
    # 1. TABS SYSTEM
    tab1, tab2, tab3 = st.tabs(["📊 Analytics", "🔮 Predictions", "📂 Data Logs"])

    with tab1:
        # Metrics Row
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Total Spending", f"₹{total_expense:,.0f}")
        m2.metric("Remaining Balance", f"₹{balance:,.0f}")
        
        utilization = (total_expense / budget_goal) * 100
        m3.metric("Budget Utilization", f"{utilization:.1f}%")
        m4.metric("Income Logged", f"₹{total_income:,.0f}")

        st.divider()

        # Visual Analytics
        col_l, col_r = st.columns(2)
        with col_l:
            # Hierarchy chart (Expenses only)
            expense_df = df[df['Category'] != 'Salary']
            fig_pie = px.sunburst(expense_df, path=['Month', 'Category'], values='Amount', 
                                  title="Where Your Money Goes", template="plotly_dark",
                                  color_discrete_sequence=px.colors.qualitative.Pastel)
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col_r:
            # Trend chart
            trend = expense_df.groupby('Date')['Amount'].sum().reset_index()
            fig_area = px.area(trend, x='Date', y='Amount', title="Daily Spending Flow", template="plotly_dark")
            fig_area.update_traces(line_color='#00CC96', fillcolor='rgba(0, 204, 150, 0.2)')
            st.plotly_chart(fig_area, use_container_width=True)

    with tab2:
        st.subheader("💡 Smart Forecasts")
        days_passed = (datetime.now() - df['Date'].min()).days + 1
        avg_daily_spend = total_expense / days_passed
        projected_spend = avg_daily_spend * 30
        
        c1, c2 = st.columns(2)
        with c1:
            st.info(f"**Predicted Monthly Expense:** ₹{projected_spend:,.0f}")
            st.write(f"Average Daily Spend: ₹{avg_daily_spend:,.0f}")
        with c2:
            if projected_spend > budget_goal:
                st.error(f"⚠️ Warning: You might exceed your budget by ₹{projected_spend - budget_goal:,.0f}!")
            else:
                st.success("✅ Good news: You are on track to stay within your budget!")

    with tab3:
        st.subheader("Transaction History")
        st.dataframe(df.sort_values('Date', ascending=False), use_container_width=True)
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Export Report", data=csv, file_name="fintrack_report.csv")

else:
    st.info("To add  transaction from Sidebar so that analytics start!")