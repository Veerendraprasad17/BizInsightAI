# BizInsight AI — Day 1 prototype

A beginner-friendly business analytics dashboard built with Streamlit.

## Requirements
- Python 3.10 or newer
- Internet connection for the first package installation

## Windows setup

1. Open this folder in VS Code.
2. Open Terminal → New Terminal.
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

4. Activate it:

   ```powershell
   .venv\Scripts\activate
   ```

   If PowerShell blocks activation, use Command Prompt terminal instead, or run:

   ```powershell
   .venv\Scripts\python.exe -m pip install -r requirements.txt
   .venv\Scripts\python.exe -m streamlit run app.py
   ```

5. Install packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

6. Start the app:

   ```powershell
   python -m streamlit run app.py
   ```

7. Your browser should open at `http://localhost:8501`.

## Data format

Your CSV or Excel file must contain these exact column names:
- Order Date
- Product
- Quantity
- Sales
- Profit

Example: see `sample_sales.csv`.

## What this prototype does
- Uploads CSV and Excel files
- Calculates sales, profit, order count and profit margin
- Shows monthly sales and top products
- Produces rule-based insights

The insights are not powered by a generative AI model yet. This is intentional: first make the core product work reliably, then validate it with real businesses.
