import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="BizInsight AI", page_icon="📊", layout="wide")

st.title("📊 BizInsight AI")
st.caption("Turn your sales spreadsheet into clear business insights.")

st.info(
    "Upload a CSV or Excel file with columns for Order Date, Product, Quantity, "
    "Sales and Profit. You can also try the sample file included with this project."
)

@st.cache_data
def load_data(file):
    if file.name.lower().endswith(".csv"):
        return pd.read_csv(file)
    return pd.read_excel(file)

def clean_data(df):
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]

    required = ["Order Date", "Product", "Quantity", "Sales", "Profit"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))

    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    for col in ["Quantity", "Sales", "Profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["Order Date", "Product", "Quantity", "Sales", "Profit"])
    if df.empty:
        raise ValueError("No valid rows found. Check your dates and numeric values.")
    return df

uploaded_file = st.file_uploader("Upload your sales file", type=["csv", "xlsx"])

if uploaded_file is not None:
    try:
        raw_df = load_data(uploaded_file)
        df = clean_data(raw_df)
    except Exception as exc:
        st.error(f"Could not read your file: {exc}")
        st.stop()
else:
    st.warning("No file uploaded yet. Showing the included sample sales data.")
    sample_path = Path(__file__).parent / "sample_sales.csv"
    df = clean_data(pd.read_csv(sample_path))

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = len(df)
total_units = df["Quantity"].sum()
profit_margin = (total_profit / total_sales * 100) if total_sales else 0

st.subheader("Business overview")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total sales", f"₹{total_sales:,.0f}")
c2.metric("Total profit", f"₹{total_profit:,.0f}")
c3.metric("Orders", f"{total_orders:,}")
c4.metric("Profit margin", f"{profit_margin:.1f}%")

st.divider()

df["Month"] = df["Order Date"].dt.to_period("M").astype(str)
monthly = df.groupby("Month", as_index=False)["Sales"].sum()
products = (
    df.groupby("Product", as_index=False)
      .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Units=("Quantity", "sum"))
      .sort_values("Sales", ascending=False)
)

left, right = st.columns(2)
with left:
    st.subheader("Monthly sales")
    fig = px.bar(monthly, x="Month", y="Sales", title="Sales by month")
    fig.update_layout(xaxis_title="", yaxis_title="Sales (₹)", margin=dict(t=45, b=10))
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Top products")
    top_products = products.head(8).sort_values("Sales")
    fig = px.bar(top_products, x="Sales", y="Product", orientation="h", title="Top products by sales")
    fig.update_layout(xaxis_title="Sales (₹)", yaxis_title="", margin=dict(t=45, b=10))
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Product performance")
st.dataframe(products, use_container_width=True, hide_index=True)

st.subheader("💡 Business insights")
best_product = products.iloc[0]
best_month = monthly.loc[monthly["Sales"].idxmax()]
worst_month = monthly.loc[monthly["Sales"].idxmin()]

insights = [
    f"Your highest-selling product is **{best_product['Product']}**, generating ₹{best_product['Sales']:,.0f} in sales.",
    f"Your strongest month in this dataset is **{best_month['Month']}**, with sales of ₹{best_month['Sales']:,.0f}.",
    f"Your lowest-sales month in this dataset is **{worst_month['Month']}**, with sales of ₹{worst_month['Sales']:,.0f}.",
    f"Your overall profit margin is **{profit_margin:.1f}%**."
]
for item in insights:
    st.markdown("- " + item)

st.caption(
    "Prototype note: Insights are calculated from the uploaded data using Python rules. "
    "This is a learning/demo app, not financial or accounting advice."
)
