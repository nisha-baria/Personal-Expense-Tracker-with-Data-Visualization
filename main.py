import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# 1. Synthetic Data Creation (For Simulation)
def load_data():
    data = {
        'Date': ['2026-05-01', '2026-05-02', '2026-05-03'],
        'Category': ['Food', 'Transport', 'Shopping'],
        'Amount': [500, 200, 1500]
    }
    return pd.DataFrame(data)

# 2. Streamlit UI
st.title("💸 Personal Expense Tracker")
df = load_data()

# 3. Visualization
st.subheader("Category-wise Spending")
fig, ax = plt.subplots()
df.groupby('Category')['Amount'].sum().plot(kind='bar', ax=ax)
st.pyplot(fig)

# 4. Report Export
if st.button('Export Report'):
    df.to_csv("exports/monthly_report.csv")
    st.success("Report Saved!")