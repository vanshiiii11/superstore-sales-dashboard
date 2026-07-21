# Superstore Sales Dashboard

An interactive Streamlit dashboard analyzing sales, profit, and regional performance for a fictitious superstore, built on the widely-used Superstore dataset (9,994 orders, 2014–2017).

## Features
- **KPI cards**: Total Sales, Total Profit, Total Orders, Average Discount
- **Filters**: Region, Category, and Order Date range (sidebar)
- **Sales by Category** (bar chart)
- **Sales Share by Region** (donut chart)
- **Monthly Sales Trend** (line chart)
- **Top 10 Sub-Categories by Profit** (horizontal bar chart)
- **Detailed data table** with CSV export of the filtered view

## Tech Stack
- Python, Pandas (data cleaning & aggregation)
- Streamlit (web app framework)
- Plotly Express (interactive visualizations)

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
The app will open at `http://localhost:8501`.

## Deploy
Deployed via [Streamlit Community Cloud](https://streamlit.io/cloud) — connect this GitHub repo, set `app.py` as the entry point, and deploy.

## Dataset
Superstore sales dataset — a standard public dataset commonly used for BI/analytics practice (originally distributed with Tableau sample workbooks).

## Author
Vanshika Motwani
