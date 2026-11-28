# Minor Project Report
## Personal Expense Tracker Web Application

### 1. Introduction
The Personal Expense Tracker is a web application that helps users record and monitor their income and daily expenses. It presents financial summaries and charts so users can understand where their money is going.

### 2. Problem Statement
People may find it difficult to maintain a clear record of daily spending. Paper records can be misplaced, and manual calculations take time. This project provides a simple digital method to store and review transactions.

### 3. Objectives
- Record income and expenses.
- Organize transactions by category and date.
- Calculate total income, total expenses, and remaining balance.
- Display summaries using charts.
- Store records in a local database.

### 4. Technologies Used
- Python: application logic.
- Streamlit: browser-based user interface.
- SQLite: local database.
- Pandas: data handling.
- Plotly: interactive charts.

### 5. System Modules
1. Transaction Entry: accepts type, category, amount, date, and note.
2. Summary Dashboard: calculates income, expenses, and balance.
3. Category Analysis: displays expenses by category.
4. Monthly Analysis: compares monthly income and expenses.
5. Transaction History: filters, displays, deletes, and exports records.

### 6. Working
The user enters a transaction in the sidebar. Python validates the amount and stores the record in SQLite. The application reads saved transactions, calculates totals, and updates the dashboard and charts. The user can filter the history, delete a record, or export records to CSV.

### 7. Database Design
Table: `transactions`

| Field | Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| txn_date | TEXT | Transaction date |
| txn_type | TEXT | Income or Expense |
| category | TEXT | Transaction category |
| amount | REAL | Transaction amount |
| note | TEXT | Optional description |

### 8. Advantages
- Simple interface.
- Fast transaction entry.
- Automatic calculations.
- Visual monthly and category summaries.
- Local data storage.
- CSV export.

### 9. Limitations
- Data is stored on the computer running the application.
- This version does not include user login or cloud synchronization.
- The dashboard is intended for personal record keeping, not banking or accounting certification.

### 10. Future Scope
- User login and multiple accounts.
- Cloud database and synchronization.
- Monthly budget limits and alerts.
- Recurring transactions.
- Mobile-friendly enhancements.

### 11. Conclusion
The Personal Expense Tracker demonstrates how Python, Streamlit, and SQLite can be combined to build a useful browser-based application. It makes recording and reviewing personal transactions easier through automatic summaries and visual reports.
