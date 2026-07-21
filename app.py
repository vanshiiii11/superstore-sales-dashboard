import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- Page Config ----------------
st.set_page_config(page_title="Superstore Sales Dashboard", page_icon=":bar_chart:", layout="wide")

st.title(":bar_chart: Superstore Sales Dashboard")
st.markdown("Interactive dashboard analyzing sales, profit, and regional performance for a fictitious superstore.")

# ---------------- Load Data ----------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/Superstore.csv", encoding="utf-8-sig")
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d/%m/%Y", errors="coerce")
    return df

df = load_data()

# ---------------- Sidebar Filters ----------------
st.sidebar.header("Filter Options")

region = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

category = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

min_date, max_date = df["Order Date"].min(), df["Order Date"].max()
date_range = st.sidebar.date_input("Order Date Range", value=(min_date, max_date),
                                    min_value=min_date, max_value=max_date)

# ---------------- Apply Filters ----------------
if len(date_range) == 2:
    start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
else:
    start_date, end_date = min_date, max_date

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category)) &
    (df["Order Date"] >= start_date) &
    (df["Order Date"] <= end_date)
]

# ---------------- KPI Cards ----------------
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
avg_discount = filtered_df["Discount"].mean() * 100 if len(filtered_df) else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Avg. Discount", f"{avg_discount:.1f}%")

st.markdown("---")

# ---------------- Charts Row 1 ----------------
c1, c2 = st.columns(2)

with c1:
    sales_by_category = filtered_df.groupby("Category", as_index=False)["Sales"].sum()
    fig1 = px.bar(sales_by_category, x="Category", y="Sales", title="Sales by Category",
                  color="Category", text_auto=".2s")
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    sales_by_region = filtered_df.groupby("Region", as_index=False)["Sales"].sum()
    fig2 = px.pie(sales_by_region, names="Region", values="Sales", title="Sales Share by Region", hole=0.4)
    st.plotly_chart(fig2, use_container_width=True)

# ---------------- Charts Row 2 ----------------
c3, c4 = st.columns(2)

with c3:
    monthly_sales = filtered_df.groupby(pd.Grouper(key="Order Date", freq="ME"))["Sales"].sum().reset_index()
    fig3 = px.line(monthly_sales, x="Order Date", y="Sales", title="Monthly Sales Trend", markers=True)
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    top_products = (filtered_df.groupby("Sub-Category", as_index=False)["Profit"].sum()
                     .sort_values("Profit", ascending=False).head(10))
    fig4 = px.bar(top_products, x="Profit", y="Sub-Category", orientation="h",
                  title="Top 10 Sub-Categories by Profit", color="Profit", color_continuous_scale="RdYlGn")
    fig4.update_layout(yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig4, use_container_width=True)

# ---------------- Data Table ----------------
st.markdown("---")
st.subheader("Detailed Data")
st.dataframe(filtered_df, use_container_width=True)

csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button("Download Filtered Data as CSV", data=csv, file_name="filtered_superstore_data.csv", mime="text/csv")
