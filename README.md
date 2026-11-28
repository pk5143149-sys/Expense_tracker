# Personal Expense Tracker

A simple browser-based expense tracker built with Python, Streamlit, SQLite, Pandas, and Plotly.

## Features
- Add income and expenses
- Categorize transactions
- Automatic income, expense, and balance calculation
- Expense category pie chart
- Monthly income/expense bar chart
- Transaction history with filters
- Delete a transaction
- Export transactions to CSV
- Local SQLite database storage

## Requirements
- Python 3.9 or newer
- Internet connection for the first-time package installation

## Setup on Windows
1. Extract the ZIP file.
2. Open the extracted `personal_expense_tracker` folder.
3. Click the folder address bar, type `cmd`, and press Enter.
4. Create a virtual environment (recommended):

   ```bash
   python -m venv venv
   ```

5. Activate it:

   ```bash
   venv\Scripts\activate
   ```

6. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

7. Start the application:

   ```bash
   streamlit run app.py
   ```

8. Your browser should open automatically. If it does not, open:

   `http://localhost:8501`

## Setup on macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## How to use
1. Use the left sidebar to choose Income or Expense.
2. Select a category, enter an amount, choose a date, and optionally add a note.
3. Click **Save Transaction**.
4. View totals and charts on the dashboard.
5. Use the history filter to view only income or expenses.
6. Export records with the CSV download button.

## Database
The app automatically creates `expenses.db` in the project folder on first run. It stores transaction date, type, category, amount, and note.

## Troubleshooting
- If `python` is not recognized on Windows, install Python and enable **Add Python to PATH**, then reopen Command Prompt.
- If `streamlit` is not recognized, activate the virtual environment and run `python -m pip install -r requirements.txt`.
- To stop the app, return to the terminal and press `Ctrl + C`.
