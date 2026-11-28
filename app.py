import sqlite3
from datetime import date, datetime
import pandas as pd
import plotly.express as px
import streamlit as st

DB_NAME = "expenses.db"

st.set_page_config(page_title="Personal Expense Tracker", page_icon="💰", layout="wide")

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                txn_date TEXT NOT NULL,
                txn_type TEXT NOT NULL CHECK(txn_type IN ('Income', 'Expense')),
                category TEXT NOT NULL,
                amount REAL NOT NULL CHECK(amount > 0),
                note TEXT
            )
        """)
        conn.commit()

def add_transaction(txn_date, txn_type, category, amount, note):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO transactions (txn_date, txn_type, category, amount, note) VALUES (?, ?, ?, ?, ?)",
            (txn_date.isoformat(), txn_type, category, float(amount), note.strip())
        )
        conn.commit()

def load_transactions():
    with get_connection() as conn:
        return pd.read_sql_query(
            "SELECT id, txn_date, txn_type, category, amount, note FROM transactions ORDER BY txn_date DESC, id DESC",
            conn
        )

def delete_transaction(txn_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM transactions WHERE id = ?", (int(txn_id),))
        conn.commit()

init_db()

st.title("💰 Personal Expense Tracker")
st.caption("Track your income, expenses, and savings in one simple dashboard.")

with st.sidebar:
    st.header("➕ Add Transaction")
    with st.form("transaction_form", clear_on_submit=True):
        txn_type = st.selectbox("Transaction type", ["Expense", "Income"])
        categories = (
            ["Food", "Travel", "Shopping", "Bills", "Education", "Health", "Entertainment", "Other"]
            if txn_type == "Expense"
            else ["Salary", "Business", "Pocket Money", "Gift", "Other Income"]
        )
        category = st.selectbox("Category", categories)
        amount = st.number_input("Amount (₹)", min_value=1.0, step=50.0, format="%.2f")
        txn_date = st.date_input("Date", value=date.today())
        note = st.text_input("Note (optional)", placeholder="e.g. Lunch / Bus fare")
        submitted = st.form_submit_button("Save Transaction", use_container_width=True)
        if submitted:
            add_transaction(txn_date, txn_type, category, amount, note)
            st.success("Transaction saved!")
            st.rerun()

df = load_transactions()

if not df.empty:
    df["txn_date"] = pd.to_datetime(df["txn_date"])
    total_income = df.loc[df["txn_type"] == "Income", "amount"].sum()
    total_expense = df.loc[df["txn_type"] == "Expense", "amount"].sum()
else:
    total_income = 0.0
    total_expense = 0.0

balance = total_income - total_expense

c1, c2, c3 = st.columns(3)
c1.metric("Total Income", f"₹{total_income:,.2f}")
c2.metric("Total Expense", f"₹{total_expense:,.2f}")
c3.metric("Current Balance", f"₹{balance:,.2f}", delta=f"₹{balance:,.2f}")

st.divider()

left, right = st.columns(2)
with left:
    st.subheader("📊 Expense by Category")
    expenses = df[df["txn_type"] == "Expense"] if not df.empty else pd.DataFrame()
    if not expenses.empty:
        category_data = expenses.groupby("category", as_index=False)["amount"].sum()
        fig = px.pie(category_data, names="category", values="amount", hole=0.45)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No expenses yet. Add an expense from the sidebar to see the chart.")

with right:
    st.subheader("📅 Monthly Overview")
    if not df.empty:
        monthly = df.copy()
        monthly["month"] = monthly["txn_date"].dt.to_period("M").astype(str)
        monthly_summary = monthly.pivot_table(
            index="month", columns="txn_type", values="amount", aggfunc="sum", fill_value=0
        ).reset_index()
        for col in ["Income", "Expense"]:
            if col not in monthly_summary.columns:
                monthly_summary[col] = 0
        fig = px.bar(monthly_summary, x="month", y=["Income", "Expense"], barmode="group")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Monthly chart will appear after you add transactions.")

st.divider()
st.subheader("🧾 Transaction History")

if not df.empty:
    filter_type = st.selectbox("Filter transactions", ["All", "Income", "Expense"])
    shown = df.copy()
    if filter_type != "All":
        shown = shown[shown["txn_type"] == filter_type]

    display_df = shown.rename(columns={
        "id": "ID", "txn_date": "Date", "txn_type": "Type",
        "category": "Category", "amount": "Amount (₹)", "note": "Note"
    })
    st.dataframe(display_df, use_container_width=True, hide_index=True)

    st.download_button(
        "⬇️ Download transactions as CSV",
        data=shown.to_csv(index=False).encode("utf-8"),
        file_name="my_transactions.csv",
        mime="text/csv"
    )

    st.markdown("**Delete a transaction**")
    ids = shown["id"].tolist()
    if ids:
        selected_id = st.selectbox("Select transaction ID", ids)
        if st.button("Delete selected transaction", type="secondary"):
            delete_transaction(selected_id)
            st.success(f"Transaction #{selected_id} deleted.")
            st.rerun()
else:
    st.info("Your transaction history is empty. Add your first income or expense using the form on the left.")

st.caption("Data is saved locally in an SQLite database file named expenses.db.")
